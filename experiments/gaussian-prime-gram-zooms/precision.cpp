// Independent, extended-precision audit of the Gram observations.
// Driven by precision.py. The original program used binary64 loggamma and digamma.
#include <algorithm>
#include <cmath>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
using Real = long double;
constexpr int N=250000, J=385, K=256;
struct Point {Real x,y;};
struct Original {double x,y;};
static_assert(sizeof(Point)==2*sizeof(Real) && sizeof(Original)==2*sizeof(double));
static_assert(std::numeric_limits<Real>::digits>=64,
              "Use a platform with extended-precision long double");
const Real pi=std::acos(-1.L);

// Asymptotic expansion of theta(t), with c_k/t^(2k-1), 1<=k<=8.
// c_k=(1-2^(1-2k))*abs(B_(2k))/(4k(2k-1)). Here t>=g1>23.
Real invert(int n) {
    static const std::vector<Real> coef=[] {
        const Real B[]={1.L/6,1.L/30,1.L/42,1.L/30,5.L/66,691.L/2730,7.L/6,3617.L/510};
        std::vector<Real> c;
        for(int k=1;k<=8;k++)
            c.push_back((1-std::ldexp(1.L,1-2*k))*B[k-1]/(4*k*(2*k-1)));
        return c;
    }();
    Real t=2*pi*(n+3);
    for(int iter=0;iter<12;iter++) {
        const Real lg=std::log(t/(2*pi)), inv2=1/(t*t);
        Real q=0,der=0;
        for(int i=7;i>=0;i--) {
            q=q*inv2+coef[i];
            der=der*inv2+(2*i+1)*coef[i];
        }
        const Real dt=((t/2*(lg-1)-pi*(n+.125L))+q/t)/(lg/2-der*inv2);
        t-=dt;
        if(std::abs(dt)<=t*2*std::numeric_limits<Real>::epsilon()) break;
    }
    return t;
}

bool prime(int n) {
    if(n<2) return false;
    for(int p=2;p*p<=n;p++) if(n%p==0) return false;
    return true;
}
bool hit(int a,int b) {
    int c=std::abs(a+b);
    return (a && b) ? prime(a*a+b*b) : c%4==3 && prime(c);
}
template<class T> int cell(T z){return z<0 ? -int(-z+T(.5)) : int(z+T(.5));}

template<class T> void save(const std::string& path,const T* arr,int n){
    std::ofstream f(path,std::ios::binary);
    if(!f.write(reinterpret_cast<const char*>(arr),sizeof(T)*n)) throw std::runtime_error(path);
}
struct Suspect {int n,a,b,c,d; Real margin;};
void audit(const std::string& name, const Point* z, int offset, const double *scale,
           std::ofstream& out) {
    std::vector<Original> w(N);
    std::ifstream f(name+".bin",std::ios::binary);
    if(!f.read(reinterpret_cast<char*>(w.data()),sizeof(Original)*N)||f.peek()!=EOF)
        throw std::runtime_error("Missing or invalid "+name+".bin");
    save(name+".bin.prec",z,N);
    std::vector<std::vector<Suspect>> events(J);
    #pragma omp parallel for
    for(int j=0;j<J;j++){
        const Real s=std::exp2(Real(j-128)/32);
        for(int i=0;i<N;i++){
            int a=cell(w[i].x*scale[j]), b=cell(w[i].y*scale[j]);
            Real x=z[i].x*s, y=z[i].y*s;
            int c=cell(x), d=cell(y);
            Real margin=.5L-std::max(std::abs(x-c),std::abs(y-d));
            if(a!=c || b!=d || margin<=1e-8L)
                events[j].push_back({offset+i+1,a,b,c,d,margin});
        }
    }
    for(int j=0;j<J;j++) for(auto v:events[j])
        out<<name<<','<<v.n<<','<<j-128<<','<<scale[j]<<','<<v.a<<','<<v.b<<','
           <<v.c<<','<<v.d<<','<<int(hit(v.a,v.b))<<','<<int(hit(v.c,v.d))<<','
           <<v.margin<<'\n';
}
} // namespace

#ifndef GRAM_NO_MAIN
int main(){
    double scale[J];
    int bytes;
    if(!(std::cin>>bytes) || bytes!=sizeof(Real)) throw std::runtime_error("long double ABI");
    for(auto& v:scale) if(!(std::cin>>v)) throw std::runtime_error("scale input");
    std::vector<Real> g(2*N);
    std::vector<Point> full(2*N), sub(2*N);
    Real logk[K+1],wt[K+1];
    bool ordinary[K+1];
    for(int k=1;k<=K;k++){
        logk[k]=std::log(Real(k));
        wt[k]=1/std::sqrt(Real(k));
        ordinary[k]=prime(k);
    }
    #pragma omp parallel for schedule(dynamic,1024)
    for(int i=0;i<2*N;i++) {
        Real t=invert(i+1);
        g[i]=t;
        int m=int(std::sqrt(t/(2*pi)));
        if(m<1 || m>K) std::abort();
        Point a{0,0},b{0,0};
        for(int k=m;k>=1;k--){
            Real alpha=t*logk[k],x=std::cos(alpha)*wt[k],y=std::sin(alpha)*wt[k];
            a.x+=x; a.y+=y;
            if(ordinary[k]){b.x+=x;b.y+=y;}
        }
        full[i]=a;
        sub[i]=b;
    }
    save("gram_times.bin.prec",g.data(),2*N);
    std::ofstream out("precision_boundaries.csv");
    out<<std::setprecision(18)
       <<"cloud,n,log2_numerator_over_32,scale,old_x,old_y,ref_x,ref_y,old_hit,ref_hit,margin\n";
    for(int j=0;j<2;j++) {
        std::string name=j ? "later":"gram";
        audit(name+"E",full.data()+j*N,j*N,scale,out);
        audit(name+"P",sub.data()+j*N,j*N,scale,out);
    }
    if(!out) throw std::runtime_error("precision_boundaries.csv");
    std::cout<<"long double significand bits: "<<std::numeric_limits<Real>::digits<<"\n";
}
#endif
