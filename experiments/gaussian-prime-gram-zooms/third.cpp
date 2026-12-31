// Reuse the extended-precision theta inversion and binary format of precision.cpp.
#define GRAM_NO_MAIN
#include "precision.cpp"

int main() {
    constexpr int limit=320;
    std::vector<Point> full(N),sub(N);
    Real logs[limit+1],weights[limit+1];
    bool flags[limit+1];
    for(int k=1;k<=limit;k++){
        logs[k]=std::log(Real(k));
        weights[k]=1/std::sqrt(Real(k));
        flags[k]=prime(k);
    }
    #pragma omp parallel for schedule(dynamic,1024)
    for(int i=0;i<N;i++){
        Real t=invert(2*N+i+1);
        int m=int(std::sqrt(t/(2*pi)));
        if(m<1 || m>limit) std::abort();
        Point a{0,0},b{0,0};
        for(int k=m;k>=1;k--){
            Real angle=t*logs[k], x=std::cos(angle)*weights[k], y=std::sin(angle)*weights[k];
            a.x+=x; a.y+=y;
            if(flags[k]) {b.x+=x; b.y+=y;}
        }
        full[i]=a; sub[i]=b;
    }
    save("thirdE.bin.prec",full.data(),N);
    save("thirdP.bin.prec",sub.data(),N);
    std::cout<<std::setprecision(18)<<"Third block: "<<invert(2*N+1)<<" to "<<invert(3*N)<<"\n";
    return 0;
}
