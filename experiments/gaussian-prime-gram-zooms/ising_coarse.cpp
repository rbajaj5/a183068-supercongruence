// Coarse orientation diagnostics for the geometry variants in ISING.md.
// After precision.py, compile with -std=c++17 -O3 -fopenmp -ffp-contract=off.
// Run ./ising_coarse > ising_coarse.csv
#include <array>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
constexpr int N=250000, A=256, G=9, R=16;
constexpr const char* names[G]={"center","x_plus","x_minus","y_plus","y_minus",
    "stretch_x","stretch_y","metric_plus","metric_minus"};
struct Point {double x,y;};
struct Cell {int a,b;};

bool prime(int n) {
    if(n<2) return false;
    for(int d=2;d*d<=n;d++) if(n%d==0) return false;
    return true;
}
int mask[R+1][R+1];
inline int hit(int a,int b) {return mask[std::abs(a)][std::abs(b)];}
inline int nearest(double u) {return u<0 ? -int(-u+.5):int(u+.5);}

// For rho = ±1/2 and residuals u,v in [-1/2,1/2], no diagonal
// step beats both the rounded cell and the best axis step. More
// generally, the minimal cost for an integer step (a,b), relative
// to staying put and minimized over this residual square, is
// a²+b²+2 rho ab - |a+rho b| - |b+rho a|. Check the nearest
// corners or use the coordinate-wise necessary optimality bounds
// |u-a+rho(v-b)|, |v-b+rho(u-a)| <= 1/2, which imply that each
// coordinate is within 1 of the best site. Ties favor staying then x.
inline Cell metric(int a,int b,double u,double v,double rho) {
    double gx=u+rho*v, gy=v+rho*u;
    if(std::abs(gx)>=std::abs(gy)) {
        if(std::abs(gx)>.5) a+=gx>0 ? 1:-1;
    } else if(std::abs(gy)>.5) b+=gy>0 ? 1:-1;
    return {a,b};
}

void check_metric() {
    for(double r:{-.5,.5}) for(int i=-128;i<=128;i++) for(int j=-128;j<=128;j++) {
        const double x=i/64.,y=j/64.;
        const int a=nearest(x),b=nearest(y);
        Cell c=metric(a,b,x-a,y-b,r);
        auto d=[&](int h,int k) {
            double u=x-h,v=y-k;
            return u*u+v*v+2*r*u*v;
        };
        for(int h=a-2;h<=a+2;h++) for(int k=b-2;k<=b+2;k++)
            if(d(h,k)<d(c.a,c.b)) throw std::runtime_error("oblique nearest cell");
    }
}

void scan(std::string name,int expected) {
    const double scale=std::exp2(name.back()=='P' ? -8./32:-30./32);
    std::ifstream f(name+".bin.prec",std::ios::binary);
    std::vector<long double> raw(2*N);
    if(!f.read(reinterpret_cast<char*>(raw.data()),sizeof(long double)*raw.size()) || f.peek()!=EOF)
        throw std::runtime_error("missing or invalid "+name+".bin.prec");
    std::vector<Point> points(N);
    for(int i=0;i<N;i++) {
        const double x=raw[2*i], y=raw[2*i+1];
        if(!(1.1*scale*std::hypot(x,y)+2<R)) throw std::runtime_error("mask radius");
        points[i]={x,y};
    }
    std::array<std::array<int,G>,A> counts{};
    #pragma omp parallel for schedule(static)
    for(int k=0;k<A;k++) {
        const double theta=2*std::acos(-1.)*k/A, c=std::cos(theta), s=std::sin(theta);
        std::array<int,G> row{};
        for(auto p:points) {
            double x=scale*(c*p.x-s*p.y),y=scale*(s*p.x+c*p.y);
            int a=nearest(x),b=nearest(y);
            row[0]+=hit(a,b);
            row[1]+=hit(nearest(x+.25),b);
            row[2]+=hit(nearest(x-.25),b);
            row[3]+=hit(a,nearest(y+.25));
            row[4]+=hit(a,nearest(y-.25));
            row[5]+=hit(nearest(1.1*x),nearest(y/1.1));
            row[6]+=hit(nearest(x/1.1),nearest(1.1*y));
            Cell pos=metric(a,b,x-a,y-b,.5),neg=metric(a,b,x-a,y-b,-.5);
            row[7]+=hit(pos.a,pos.b);
            row[8]+=hit(neg.a,neg.b);
        }
        counts[k]=row;
    }
    if(counts[0][0]!=expected) throw std::runtime_error("center differs from audited Gram hits");
    // Rotating the cloud by a quarter turn maps each rule to a partner.
    constexpr int partner[G]={0,4,3,1,2,6,5,8,7};
    for(int k=0;k<A;k++) for(int h=0;h<G;h++)
        if(counts[(k+A/4)%A][h]!=counts[k][partner[h]])
            throw std::runtime_error("quarter-turn check");
    for(int h=0;h<G;h++) {
        int obs=counts[0][h], rank=0;
        double mean=0;
        for(auto row:counts) {
            rank+=row[h]<=obs;
            mean+=row[h]/double(A);
        }
        std::cout<<(name[0]=='g' ? "first":"later")<<','<<name.back()<<','<<scale<<','<<names[h]
                 <<','<<obs<<','<<mean<<','<<100.*obs/N<<','<<100.*mean/N<<','<<100.*(obs-mean)/N
                 <<','<<rank<<','<<A<<','<<rank/double(A)<<'\n';
    }
}
}

int main() {
    check_metric();
    for(int a=0;a<=R;a++) for(int b=0;b<=R;b++)
        mask[a][b]=(a&&b) ? prime(a*a+b*b) : (a+b)%4==3 && prime(a+b);
    std::cout<<std::setprecision(14)
        <<"period,cloud,scale,geometry,hits,rotation_mean_hits,hit_pct,rotation_mean_pct,gap_pp,lower_rank,angles,lower_fraction\n";
    // Anchors from audited_gram_hits.csv at the original two zooms.
    scan("gramE",36656);
    scan("gramP",61424);
    scan("laterE",38159);
    scan("laterP",64833);
}
