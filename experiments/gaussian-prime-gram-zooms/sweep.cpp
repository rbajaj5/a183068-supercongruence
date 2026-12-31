// Sweep nearest Gaussian-prime occupancy for every grid spacing in a finite range.
// g++ -O3 -std=c++17 sweep.cpp -o sweep
// ./sweep full.bin prime.bin > extrema.csv
// Inputs: interleaved little-endian binary64 (real, imaginary) pairs, no header.
// Axes are fixed, no translation. Each coordinate of s*z rounds to the nearest
// integer, with exact half-ties away from zero.  Boundaries are binary64 quotients.
// Octaves have closed endpoints for extrema and (lo,hi] for counting transitions.
// The first attaining scale is the left endpoint of each selected plateau.
// A crossing changes a cell, a flip changes >=1 point's prime status, and a
// change alters the TOTAL occupancy. Each counts distinct scales after grouping.

#include <algorithm>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
constexpr double start = 1.0/16, finish = 256;
constexpr double inf = std::numeric_limits<double>::infinity();
using count_t = std::int64_t;
struct Point {
    double x, y, tx, ty;
    int i, j;
    bool hit;
};
struct Event { double scale; int delta; };
inline double next_crossing(int i, double x) {
    return x == 0 ? inf : (i + 0.5)/x;
}
// Match the exact same quotient convention used for later transitions.
int initial(double x) {
    int i = int(start*x + 0.5);
    while (i > 0 && next_crossing(i-1, x) > start) --i;
    while (next_crossing(i, x) <= start) ++i;
    return i;
}
struct Primes {
    std::vector<bool> p;
    explicit Primes(int limit) : p(std::max(limit,1) + 1, true) {
        p[0]=p[1]=false;
        for (count_t i=2; i*i<=limit; ++i)
            if (p[i]) for(count_t j=i*i; j<=limit; j+=i) p[j]=false;
    }
    bool operator()(int i,int j) const {
        if (i && j) return p[i*i + j*j];
        return (i+j)%4 == 3 && p[i+j];
    }
};
void sweep(const std::string& file) {
    std::ifstream f(file, std::ios::binary | std::ios::ate);
    auto bytes = count_t(f.tellg());
    if (bytes<=0 || bytes%16) throw std::runtime_error("Unreadable, empty or malformed input: " + file);
    count_t n = bytes/16;
    if (n>5000000) throw std::runtime_error("Split into smaller experiments or increase memory budget");
    f.seekg(0);
    std::vector<Point> points;
    points.reserve(n);
    double rate=0;
    int limit=1;
    for (count_t k=0; k<n; ++k) {
        double xy[2];
        if (!f.read(reinterpret_cast<char*>(xy), sizeof xy)) throw std::runtime_error("Short read");
        double x=std::abs(xy[0]), y=std::abs(xy[1]);
        double a=std::ceil(finish*x+0.5), b=std::ceil(finish*y+0.5);
        if (!(a*a + b*b <= 2e9)) throw std::runtime_error("Invalid coordinate or norm exceeds sieve capacity");
        limit=std::max(limit, int(a*a+b*b));
        int i=initial(x), j=initial(y);
        points.push_back({x,y,next_crossing(i,x),next_crossing(j,y),i,j,false});
        rate+=x+y;
    }
    Primes prime(limit);
    count_t hits=0;
    for(auto& p : points) {
        p.hit=prime(p.i,p.j);
        hits+=p.hit;
    }
    // Bound memory by sorting in subintervals. At most width * rate + 2n
    // coordinate crossings in a block, up to harmless rounding at the edges.
    constexpr count_t target=8000000;
    std::vector<Event> events;
    events.reserve(std::min<double>(target, std::ceil(finish*rate))+2*n+32);
    auto frac=[&](count_t h){return double(h)/n;};
    for (double lo=start; lo<finish; lo*=2) {
        double hi=lo*2, smin=lo, smax=lo;
        count_t left=hits, low=hits, high=hits, crossings=0, flips=0, changes=0;
        int chunks=std::max(1,int(std::ceil((hi-lo)*rate/target)));
        for (int k=1; k<=chunks; ++k) {
            double end=lo+(hi-lo)*k/chunks;
            events.clear();
            for(auto& p : points) {
                while (true) {
                    double t=std::min(p.tx,p.ty);
                    if (t>end) break;
                    if (t==p.tx) p.tx=next_crossing(++p.i,p.x);
                    if (t==p.ty) p.ty=next_crossing(++p.j,p.y);
                    bool newhit=prime(p.i,p.j);
                    events.push_back({t, int(newhit)-int(p.hit)});
                    p.hit=newhit;
                }
            }
            std::sort(events.begin(),events.end(),[](auto a,auto b){return a.scale<b.scale;});
            for (std::size_t u=0; u<events.size();) {
                double t=events[u].scale;
                bool any=false;
                count_t delta=0;
                do {
                    int d=events[u++].delta;
                    any|=(d!=0);
                    delta+=d;
                } while (u<events.size() && events[u].scale==t);
                ++crossings;
                flips+=any;
                changes+=(delta!=0);
                hits+=delta;
                if (hits>high){high=hits;smax=t;}
                if (hits<low){low=hits;smin=t;}
            }
        }
        count_t check=0;
        for (auto& p:points) check+=p.hit;
        if (check!=hits || low<0 || high>n) throw std::runtime_error("Endpoint mismatch");
        std::cout<<std::quoted(file,'"','"')<<','<<n<<','<<lo<<','<<hi<<','<<left<<','<<hits<<','
                 <<frac(left)<<','<<frac(hits)<<','<<low<<','<<frac(low)<<','<<smin<<','
                 <<high<<','<<frac(high)<<','<<smax<<','<<crossings<<','<<flips<<','<<changes<<'\n';
    }
    std::cout.flush();
}
}
int main(int argc,char** argv) {
    static_assert(sizeof(double)==8 && std::numeric_limits<double>::is_iec559);
    std::uint16_t marker=1;
    if (*reinterpret_cast<unsigned char*>(&marker)!=1 || argc<2) {
        std::cerr<<"Usage on a little-endian host: ./sweep cloud.bin [cloud2.bin ...] > extrema.csv\n";
        return 2;
    }
    try {
        std::cout<<std::setprecision(17)
                 <<"file,n,lo,hi,hits_lo,hits_hi,frac_lo,frac_hi,min_hits,min_frac,min_scale,"
                    "max_hits,max_frac,max_scale,crossing_scales,flip_scales,change_scales\n";
        for (int k=1;k<argc;++k) sweep(argv[k]);
    } catch (const std::exception& e) {
        std::cerr<<e.what()<<'\n';
        return 1;
    }
}
