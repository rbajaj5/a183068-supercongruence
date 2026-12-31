// All intervals with a change in the sign of ramified minus split hits.
// The scale is binary64, with simultaneous crossings grouped and ties away.
#include <algorithm>
#include <array>
#include <cmath>
#include <fstream>
#include <iostream>
#include <iomanip>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
constexpr double start=1./16., finish=256.;
constexpr int n=250000;
struct Event {double t; int delta;};
struct Change {double t; int before,after;};
struct Walker {double x,y,tx,ty; int i,j,w;};
struct Trace {
    std::vector<Change> changes;
    std::array<int,385> zooms{};
    long long crossings=0;
};
double step(int i,double x){
    return x==0 ? std::numeric_limits<double>::infinity() : (i+.5)/x;
}
int sign(int v){return (v>0)-(v<0);}
Trace scan(std::string name) {
    std::ifstream f(name+".bin.prec",std::ios::binary);
    std::vector<long double> z(2*n);
    if(!f.read((char*)z.data(),z.size()*sizeof(long double)) || f.peek()!=EOF)
        throw std::runtime_error("bad input");
    int R=1;
    std::vector<Walker> a(n);
    for(int k=0;k<n;k++){
        auto& p=a[k];
        p.x=std::abs((double)z[2*k]); p.y=std::abs((double)z[2*k+1]);
        R=std::max(R,2+int(std::ceil(finish*std::hypot(p.x,p.y))));
        p.i=0; p.j=0;
        while(step(p.i,p.x)<=start) ++p.i;
        while(step(p.j,p.y)<=start) ++p.j;
        p.tx=step(p.i,p.x); p.ty=step(p.j,p.y);
    }
    std::vector<unsigned char> prime(R*R+1,1);
    prime[0]=prime[1]=0;
    for(int i=2;i<=R;i++) if(prime[i])
        for(int t=i*i;t<=R*R;t+=i) prime[t]=0;
    auto score=[&](int i,int j) {
        if(!i || !j) return 0;
        if(i==1 && j==1) return 1;
        return -int(prime[i*i+j*j]);
    };
    Trace out;
    int w=0;
    for(auto &p:a) w+=(p.w=score(p.i,p.j));
    out.zooms[0]=w;
    out.changes.push_back({start,w,w});
    std::vector<Event> events;
    for(int j=1;j<385;j++){
        const double hi=std::exp2((j-128)/32.);
        events.clear();
        for(auto& p:a){
            while(std::min(p.tx,p.ty)<=hi){
                double t=std::min(p.tx,p.ty);
                if(p.tx==t) p.tx=step(++p.i,p.x);
                if(p.ty==t) p.ty=step(++p.j,p.y);
                int next=score(p.i,p.j);
                if(next!=p.w) events.push_back({t,next-p.w});
                p.w=next;
                ++out.crossings;
            }
        }
        std::sort(events.begin(),events.end(),[](Event l,Event r){return l.t<r.t;});
        for(size_t i=0;i<events.size();){
            double t=events[i].t;
            int old=w;
            do {w+=events[i++].delta;} while(i<events.size() && events[i].t==t);
            if(sign(w)!=sign(old)) out.changes.push_back({t,old,w});
        }
        out.zooms[j]=w;
    }
    return out;
}
}

int main(){
    const std::array<std::string,6> name={"gramE","laterE","thirdE","gramP","laterP","thirdP"};
    std::array<Trace,6> results;
    #pragma omp parallel for schedule(dynamic)
    for(int k=0;k<6;k++) results[k]=scan(name[k]);
    std::ofstream table("alternation.csv"),audit("angular_margins.bin",std::ios::binary);
    table<<"cloud,block,lo_inclusive,hi_exclusive_except_256,margin_before,margin_at_lo,sign,events_swept\n"
         <<std::setprecision(17);
    for(int k=0;k<6;k++){
        auto& r=results[k];
        audit.write((const char*)r.zooms.data(),sizeof(int)*r.zooms.size());
        for(size_t j=0;j<r.changes.size();j++){
            auto row=r.changes[j];
            double end=(j+1<r.changes.size())?r.changes[j+1].t:finish;
            table<<name[k].back()<<','<<1+k%3<<','<<row.t<<','<<end<<','<<row.before<<','
                 <<row.after<<','<<sign(row.after)<<','<<r.crossings<<'\n';
        }
    }
    if(!audit || !table) throw std::runtime_error("write failed");
}
