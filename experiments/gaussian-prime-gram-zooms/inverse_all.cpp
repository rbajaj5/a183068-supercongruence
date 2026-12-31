// All-orbit inverse-image check for the integrated Gram grid histograms.
// g++ -std=c++17 -O3 -fopenmp inverse_all.cpp -o inverse_all
// OMP_NUM_THREADS=3 ./inverse_all > inverse_all.csv
// Requires grid-id.bin and the *.bin, *.bin.int files produced by run.sh.
// Uses binary64 cloud inputs as given. It checks integration, not cloud accuracy.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>
#ifdef _OPENMP
#include <omp.h>
#endif

using Real = long double;
using Count = std::int64_t;
static_assert(std::numeric_limits<Real>::digits >= 64, "extended precision required");
static_assert(sizeof(double) == 8 && sizeof(int) == 4, "incorrect file type widths");
constexpr int SIDE=4872, N=250000, OCT=12;
constexpr Real tol=1e-8L;
const std::array<std::string,8> names={"gramE","gramP","timeE","timeP",
                                      "laterE","laterP","nexttimeE","nexttimeP"};

template<class T> void read_block(std::ifstream &f,T* x,size_t count) {
    if (!f.read(reinterpret_cast<char*>(x),sizeof(T)*count))
        throw std::runtime_error("missing or incomplete binary input");
}
struct Grid {
    std::vector<int> id;
    std::vector<std::pair<int,int>> sites;
    Grid() : id(SIDE*SIDE) {
        std::ifstream f("grid-id.bin",std::ios::binary);
        read_block(f,id.data(),id.size());
        if (f.peek()!=EOF) throw std::runtime_error("extra grid data");
        // Test the cutoff r < 2^12.25 by the integer inequality r^4 < 2^49.
        for(int a=0;a<SIDE;++a) for(int b=0;b<SIDE;++b) {
            Count norm=a*a+b*b;
            bool ok=a>b && b>0 && ((a+b)&1) && norm*norm<(Count(1)<<49)
                    && std::gcd(a,b)==1;
            if (id[a*SIDE+b]!=(ok?int(sites.size()):-1))
                throw std::runtime_error("grid enumeration mismatch");
            if (ok) sites.emplace_back(a,b);
        }
        if (sites.size()!=3776201) throw std::runtime_error("candidate count mismatch");
    }
};

struct Stats {
    Count total=0,stored=0,only_file=0,only_inverse=0, n12=0,n10=0,n9=0,n8=0;
    Real l1=0,mx=-1,step=0,preimage=0;
    int a=-1,b=-1;
    std::string source="-";
    std::vector<Real> errors;
    void combine(const Stats &x) {
        total+=x.total; stored+=x.stored;
        only_file+=x.only_file; only_inverse+=x.only_inverse;
        n12+=x.n12; n10+=x.n10; n9+=x.n9; n8+=x.n8; l1+=x.l1;
        errors.insert(errors.end(),x.errors.begin(),x.errors.end());
        if(x.mx>mx){
            mx=x.mx; a=x.a; b=x.b; source=x.source; step=x.step; preimage=x.preimage;
        }
    }
    // Quantiles and worst 1% mean are over the union of positive supports.
    // Both-zero entries are reported separately. The mean splits the final atom.
    void write(const std::string &name,double lo,double hi) {
        std::sort(errors.begin(),errors.end());
        Count n=errors.size();
        auto quantile=[&](Count per_mille) {
            return n ? errors[(per_mille*n+999)/1000-1] : 0.L;
        };
        Real es=0;
        if(n){
            for(Count j=0;j<n/100;j++) es+=100*errors[n-1-j];
            es+=(n%100)*errors[n-1-n/100]; es/=n;
        }
        std::cout << name << ',' << lo << ',' << hi << ',' << total << ',' << stored
          << ',' << n << ',' << total-n << ',' << only_file << ',' << only_inverse
          << ',' << n12 << ',' << n10 << ',' << n9 << ',' << n8 << ',' << l1
          << ',' << quantile(500) << ',' << quantile(950) << ',' << quantile(990)
          << ',' << quantile(999) << ',' << es << ',' << std::max(0.L,mx)
          << ',' << source << ',' << a << ',' << b << ',' << step << ',' << preimage << '\n';
    }
};

void audit(const Grid &grid,const std::string &name,Stats* rows) {
    std::ifstream f(name+".bin",std::ios::binary), ref(name+".bin.int",std::ios::binary);
    std::vector<double> z(2*N);
    read_block(f,z.data(),z.size());
    if(f.peek()!=EOF) throw std::runtime_error("unexpected point count");
    const Real invln2=1.L/std::log(2.L);
    for(int j=0;j<OCT;++j) {
        const Real lo=std::ldexp(1.L,j-4),hi=lo*2;
        int len;
        read_block(ref,&len,1);
        if(len<0 || len>int(grid.sites.size())) throw std::runtime_error("bad histogram");
        std::vector<double> saved(len);
        read_block(ref,saved.data(),saved.size());
        // Never assume that unmaterialized suffixes have zero inverse mass.
        std::vector<Real> sum(grid.sites.size());
        for (int i=0;i<N;++i) {
            Real x=std::abs(z[2*i]), y=std::abs(z[2*i+1]);
            if(y>x) std::swap(x,y);
            if (!(x<18 && y>=0)) throw std::runtime_error("invalid coordinate");
            if (y==0 || x*hi<1.5L || y*hi<.5L) continue;
            // A strip a can only contribute if [a-.5,a+.5] intersects x*[lo,hi].
            // Pad the search, then intersect both coordinate preimages directly.
            int a0=std::max(2,int(lo*x+.5L)-1), a1=int(hi*x+.5L)+1;
            Real slope=y/x;
            for(int a=a0;a<=a1;++a) {
                // Across the whole strip, y*s lies in slope*[a-.5,a+.5].
                // The padding exceeds endpoint roundoff by > 1000x in this range.
                int b0=std::max(1,int((a-.5L)*slope+.5L-1e-12L));
                int b1=std::min(a-1,int((a+.5L)*slope+.5L+1e-12L));
                if(!((a+b0)&1)) ++b0;
                for(int b=b0;b<=b1;b+=2) {
                    int k=grid.id[a*SIDE+b];
                    if(k<0) continue;
                    Real u=std::max({lo,(a-.5L)/x,(b-.5L)/y});
                    Real v=std::min({hi,(a+.5L)/x,(b+.5L)/y});
                    if(v>u) sum[k]+=std::log1p((v-u)/u)*invln2;
                }
            }
        }
        Stats &r=rows[j];
        r.total=sum.size(); r.stored=len;
        for(int k=0;k<int(sum.size());++k) {
            Real v=k<len?saved[k]:0.L, w=sum[k];
            if(!(v>=0 && w>=0 && v<=N && w<=N)) throw std::runtime_error("invalid mass");
            if(!v && !w) continue;
            r.only_file+=!w; r.only_inverse+=!v;
            Real e=std::abs(v-w);
            r.errors.push_back(e); r.l1+=e;
            r.n12+=e>1e-12L; r.n10+=e>1e-10L; r.n9+=e>1e-9L; r.n8+=e>tol;
            if (e>r.mx) {
                r.mx=e; r.step=v; r.preimage=w;
                r.a=grid.sites[k].first; r.b=grid.sites[k].second;
                r.source=name+"@"+std::to_string(double(lo));
            }
        }
    }
    if(ref.peek()!=EOF) throw std::runtime_error("extra histogram data");
}
int main(){
    std::uint16_t marker=1;
    if(!*reinterpret_cast<unsigned char*>(&marker)) throw std::runtime_error("little endian required");
    Grid grid;
    std::array<Stats,8*OCT> rows;
    int threads=1;
#ifdef _OPENMP
    threads=std::min(3,omp_get_max_threads());
#endif
    #pragma omp parallel for num_threads(threads) schedule(dynamic)
    for(int i=0;i<int(names.size());++i)
        audit(grid,names[i],rows.data()+i*OCT);
    std::cout << std::setprecision(19)
      << "cloud,lo,hi,orbits,stored,positive_union,both_zero,forward_only,inverse_only,"
         "gt_1e_12,gt_1e_10,gt_1e_9,gt_1e_8,l1_abs,median_abs,q95_abs,q99_abs,q999_abs,"
         "es01_abs,max_abs,worst_cloud_at_lo,a,b,forward_at_worst,inverse_at_worst\n";
    Stats all;
    for(int i=0;i<int(rows.size());++i) {
        double lo=std::ldexp(1.,i%OCT-4);
        rows[i].write(names[i/OCT],lo,2*lo);
        all.combine(rows[i]);
    }
    all.write("all",1./16,256);
    return all.n8 || all.only_file || all.only_inverse ? 1 : 0;
}
