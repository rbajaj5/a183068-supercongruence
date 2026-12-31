// 256 full-circle rotations = 64 angles and their quarter-turn partners.
// Preserve the exact quarter-turn action by swapping the coordinates.
#include "ising_hist.cpp"
#include <array>
#include <fstream>
#include <iostream>
#include <string>
#include <omp.h>

constexpr int A=64, J=385, N=250000;
constexpr int turn[9]={0,4,3,1,2,6,5,8,7};
struct Point {double x,y;};

template<int map>
void scan(const double *xx,const double *yy,int len,const int *mask,
          const double *scales,int *counts,int *adjust){
    for(int j=0;j<J;j++){
        double s=scales[j];
        int sum=0,delta=0;
        #pragma omp simd reduction(+:sum,delta)
        for(int i=0;i<len;i++) {
            double x=s*xx[i], y=s*yy[i];
            int a,b;
            cell(map,x,y,a,b);
            int f=mask[a*a+b*b];
            sum+=f;
            if constexpr(map>=7) {
                // The odd quarter-turns prefer y over x in the original frame
                // if both movements improve the metric by equal amounts.
                int u=nearest(x),v=nearest(y);
                double r=(map==7?.5:-.5),dx=(x-u)+r*(y-v),dy=(y-v)+r*(x-u);
                if(std::abs(dx)==std::abs(dy) && std::abs(dx)>.5) {
                    v+=dy>0?1:-1;
                    delta+=mask[u*u+v*v]-f;
                }
            }
        }
        counts[map*J+j]+=sum;
        if constexpr(map>=7) adjust[map*J+j]+=delta;
    }
    if constexpr(map<8) scan<map+1>(xx,yy,len,mask,scales,counts,adjust);
}

int main() {
    std::array<double,J> scales;
    for(int k=0;k<J;k++) scales[k]=std::exp2((k-128)/32.);
    std::ofstream out("ising_angles.bin",std::ios::binary);
    for(std::string name:{"gramE","gramP","laterE","laterP"}){
        double start=omp_get_wtime();
        std::ifstream f(name+".bin.prec",std::ios::binary);
        std::vector<long double> raw(2*N);
        if(!f.read((char*)raw.data(),sizeof(long double)*raw.size()) || f.peek()!=EOF)
            throw std::runtime_error("missing or invalid "+name+".bin.prec");
        std::vector<Point> v(N);
        double maxr=0;
        for(int i=0;i<N;i++) {
            v[i]={(double)raw[2*i],(double)raw[2*i+1]};
            maxr=std::max(maxr,std::hypot(v[i].x,v[i].y));
        }
        int R=std::ceil(1.1*maxr*256)+3;
        std::vector<int> mask(R*R+1,1);
        mask[0]=mask[1]=0;
        for(int p=2;p<=R;p++) if(mask[p])
            for(int k=p*p;k<=R*R;k+=p) mask[k]=0;
        for(int p=3;p<=R;p+=4) if(mask[p]) mask[p*p]=1;
        std::vector<int> result(A*4*9*J);
        #pragma omp parallel for schedule(dynamic)
        for(int k=0;k<A;k++){
            double phi=std::acos(-1.)*.5*k/A,c=std::cos(phi),s=std::sin(phi);
            alignas(64) double xx[1024],yy[1024];
            int *dst=&result[k*9*J];
            std::array<int,9*J> adjust{};
            for(int l=0;l<N;l+=1024) {
                int len=std::min(1024,N-l);
                for(int i=0;i<len;i++){
                    auto p=v[l+i];
                    xx[i]=c*p.x-s*p.y;
                    yy[i]=s*p.x+c*p.y;
                }
                scan<0>(xx,yy,len,mask.data(),scales.data(),dst,adjust.data());
            }
            for(int g=0;g<9;g++) {
                int h=g;
                for(int q=1;q<4;q++){
                    h=turn[h];
                    for(int j=0;j<J;j++)
                        dst[(q*A*9+g)*J+j]=dst[h*J+j]+(q%2)*adjust[h*J+j];
                }
            }
        }
        out.write((const char*)result.data(),result.size()*sizeof(int));
        if(!out) throw std::runtime_error("write failed");
        std::cerr<<name<<" elapsed "<<omp_get_wtime()-start<<" s\n";
    }
}
