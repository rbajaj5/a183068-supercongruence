// From each point, follow s*|z| componentwise through every rounded cell.
// Per D4 orbit, integrate count with respect to d(log2 s) for each octave.
// Occupancy is constant between consecutive half-integer crossing scales.
#include <algorithm>
#include <cmath>
#include <fstream>
#include <vector>
#include <stdexcept>
#include <iostream>
using namespace std;
constexpr int L=4871;
double cross_at(int i, double x) { return x ? (i+.5)/x : INFINITY; }
int main(int argc,char **argv) {
    ifstream f("grid-id.bin",ios::binary);
    vector<int> id((L+1)*(L+1));
    f.read((char*)id.data(),id.size()*4);
    if (!f||f.peek()!=EOF) throw runtime_error("grid size");
    int M=*max_element(id.begin(),id.end())+1;
    #pragma omp parallel for schedule(dynamic)
    for(int i=1;i<argc;i++) {
        ifstream input(argv[i],ios::binary);
        vector<double> xy(500000);
        input.read((char*)xy.data(),xy.size()*8);
        if(!input||input.peek()!=EOF) throw runtime_error("bad cloud");
        ofstream out(string(argv[i])+".int",ios::binary);
        for(double lo=1./16.;lo<256;lo*=2.) {
            double hi=lo*2;
            // Fold once; x is always the larger magnitude.
            int len=min(M,1+int(ceil(hi*18+1))*int(ceil(hi*18+1))/2);
            vector<double> h(len,0.);
            for(int j=0;j<500000;j+=2) {
                double x=abs(xy[j]),y=abs(xy[j+1]);
                if(y>x) swap(x,y);
                if(hypot(x,y)>18) throw runtime_error("range");
                int a=int(lo*x+.5),b=int(lo*y+.5);
                double u=lo, tx=cross_at(a,x),ty=cross_at(b,y);
                while(u<hi) {
                    double v=min(hi,min(tx,ty));
                    int k=id[a*(L+1)+b];
                    if (k>=len) throw runtime_error("bound");
                    if(k>=0 && v>u) h[k]+=log2(v/u);
                    if(v==tx) tx=cross_at(++a,x);
                    if(v==ty) ty=cross_at(++b,y);
                    u=v;
                }
            }
            out.write((char*)&len,4);
            out.write((char*)h.data(),len*8);
        }
        #pragma omp critical
        cerr<<argv[i]<<" integrated"<<endl;
    }
}
