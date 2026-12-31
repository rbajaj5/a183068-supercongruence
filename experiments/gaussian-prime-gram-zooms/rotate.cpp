// Rigidly rotate the whole sample through [0,pi/2), using the same angles for every test.
// For a sum of two squares n, n=p^2 with p prime, p=3 mod 4, forces an axis point.
#include <cmath>
#include <cstdio>
#include <algorithm>
#include <vector>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <omp.h>
using namespace std;
struct Point {double x,y;};
constexpr int A=256, J=385;
int main(int argc, char **argv) {
    vector<double> scale(J);
    for(int k=0;k<J;k++) scale[k]=exp2((k-128)/32.);
    for(int f=1;f<argc;f++) {
        double begin=omp_get_wtime();
        ifstream fi(argv[f],ios::binary);
        if(!fi) throw runtime_error(argv[f]);
        vector<Point> v(250000);
        fi.read((char*)v.data(),sizeof(Point)*v.size());
        if(!fi || fi.peek()!=EOF) throw runtime_error("wrong length");
        double maxr=0;
        for (auto p:v) maxr=max(maxr,hypot(p.x,p.y));
        int r=ceil(maxr*256)+2, n=r*r+1;
        vector<int> mask(n,1);
        mask[0]=mask[1]=0;
        for(int d=2;d<=r;d++) if(mask[d]) for(int i=d*d;i<n;i+=d) mask[i]=0;
        for(int d=3;d<=r;d+=4) if(mask[d]) mask[d*d]=1;
        vector<int> result(A*J);
        #pragma omp parallel for schedule(dynamic)
        for(int a=0;a<A;a++){
            double phi=acos(-1.)*.5*a/A,c=cos(phi),s=sin(phi);
            alignas(64) double x[1024],y[1024];
            const int *mp=mask.data();
            for(int start=0;start<(int)v.size();start+=1024){
                int len=min(1024,(int)v.size()-start);
                for(int i=0;i<len;i++){
                    Point p=v[start+i]; x[i]=abs(c*p.x-s*p.y); y[i]=abs(s*p.x+c*p.y);
                }
                for(int k=0;k<J;k++){
                    double z=scale[k];
                    int total=0;
                    #pragma omp simd reduction(+:total)
                    for(int i=0;i<len;i++){
                        int u=int(x[i]*z+0.5),w=int(y[i]*z+0.5);
                        total+=mp[u*u+w*w];
                    }
                    result[a*J+k]+=total;
                }
            }
        }
        ofstream out(string(argv[f])+".rot",ios::binary);
        out.write((const char*)result.data(),result.size()*sizeof(int));
        cerr<<argv[f]<<" done in "<<omp_get_wtime()-begin<<" s"<<endl;
    }
}
