// Histogram the nine assignments. Coordinate order is significant before folding.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <vector>

static inline int nearest(double x) {
    return static_cast<int>(x + std::copysign(.5, x));
}
static inline void cell(int map, double x, double y, int& a, int& b) {
    switch (map) {
    case 1: x+=.25; break;
    case 2: x-=.25; break;
    case 3: y+=.25; break;
    case 4: y-=.25; break;
    case 5: x*=1.1; y/=1.1; break;
    case 6: x/=1.1; y*=1.1; break;
    }
    a=nearest(x); b=nearest(y);
    if (map>=7) {
        const double rho=map==7?.5:-.5;
        double u=x-a,v=y-b, dx=u+rho*v, dy=v+rho*u;
        // Select the most favorable one-step move, x first for ties.
        if (std::abs(dx)>.5 && std::abs(dx)>=std::abs(dy)) a+=(dx>0?1:-1);
        else if (std::abs(dy)>.5) b+=(dy>0?1:-1);
    }
}
extern "C" void cells(int map, int n, const double* z, int* out) {
    for(int i=0;i<n;++i) cell(map,z[2*i],z[2*i+1],out[2*i],out[2*i+1]);
}
extern "C" void histogram(int n, int J, int L, int K, int cutoff, const double *s, const double *z,
                          const int *grid, const unsigned char *axis, const char *prefix) {
    #pragma omp parallel for schedule(dynamic)
    for(int r=0;r<36;++r) {
        const int map=r/4;
        const double *q=z+2*n*(r%4);
        std::vector<int> count(K), ix;
        char path[4096];
        int len=snprintf(path,sizeof path,"%s%d.bin",prefix,r);
        assert(len>0 && len<(int)sizeof path);
        FILE *file=fopen(path,"wb");
        assert(file);
        for(int j=0;j<J;++j) {
            ix.clear();
            int fixed=0;
            for(int i=0;i<n;++i) {
                int a,b;
                cell(map,q[2*i]*s[j],q[2*i+1]*s[j],a,b);
                a=std::abs(a); b=std::abs(b);
                if(b>a) std::swap(a,b);
                assert(a<L && a*a+b*b < cutoff);
                int k=grid[a*L+b];
                if (k>=0) {
                    if(!count[k]++) ix.push_back(k);
                } else if ((a==1 && b==1) || (b==0 && axis[a])) ++fixed;
            }
            int header[2]={(int)ix.size(),fixed};
            std::vector<int> val;
            val.reserve(ix.size());
            for(int k:ix) {val.push_back(count[k]);count[k]=0;}
            if (fwrite(header,sizeof(int),2,file)!=2 ||
                fwrite(ix.data(),sizeof(int),ix.size(),file)!=ix.size() ||
                fwrite(val.data(),sizeof(int),val.size(),file)!=val.size()) std::abort();
        }
        if(fclose(file)) std::abort();
    }
}
// Exact counts (all summands are nonnegative integers totaling at most 250,000).
extern "C" void product(int rows, int width, const int *ptr, const int *ix,
                        const int *data,const float *labels,float *result) {
    #pragma omp parallel for schedule(dynamic,8)
    for(int r=0;r<rows;r++){
        float *out=result+(size_t)width*r;
        std::fill(out,out+width,0.f);
        for(int j=ptr[r];j<ptr[r+1];j++){
            const float *row=labels+(size_t)width*ix[j];
            const float scale=(float)data[j];
            #pragma omp simd
            for(int k=0;k<width;k++) out[k]+=scale*row[k];
        }
    }
}
