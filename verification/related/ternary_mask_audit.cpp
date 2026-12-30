// Independent audit. No input tables. Subset sums instead of Fourier,
// and order-ideal layers instead of selecting projected antichains.
// g++ -O3 -std=c++17 -fopenmp ternary_mask_audit.cpp -o audit
// OMP_NUM_THREADS=4 ./audit > audit.csv
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <stdexcept>
#include <vector>
using namespace std;
constexpr int LIMIT=1<<27, FULL=LIMIT-1, Q=19683;
void require(bool ok) {
    if (!ok) throw runtime_error("audit mismatch");
}
array<int,3> pos(int i) { return {i/9,i/3%3,i%3}; }

// Count all subsets with no comparable pair using a subset zeta transform.
int conflicts[27];
void list_sets(vector<uint16_t>& table, int s, int available) {
    table[s]=1;
    while (available) {
        int i=__builtin_ctz(available);
        available &= available-1;
        list_sets(table,s | (1<<i),available & ~conflicts[i]);
    }
}
vector<int> candidates() {
    vector<uint16_t> table(LIMIT);
    for (int i=0; i<27; ++i) for (int j=0; j<27; ++j) {
        auto x=pos(i), y=pos(j);
        if (x[0]<=y[0] && x[1]<=y[1] && x[2]<=y[2]) {
            conflicts[i] |= 1<<j;
            conflicts[j] |= 1<<i;
        }
    }
    list_sets(table,0,FULL);
    for (int d=1; d<LIMIT; d*=2)
        for (int i=0; i<LIMIT; i+=2*d)
            for (int j=i; j<i+d; ++j) table[j+d]+=table[j];
    require(table[FULL]==980);
    vector<int> result;
    for (int m=0; m<LIMIT; ++m)
        if (table[m]%243==8) result.push_back(m);
    return result;
}

// Generate the orbit by closure under rotation, a swap, and global duality.
set<int> images(int m) {
    vector<int> todo{m};
    set<int> group{m};
    while (!todo.empty()) {
        int x=todo.back();
        todo.pop_back();
        int a=0,b=0,c=0;
        while (x) {
            int i=__builtin_ctz(x);
            auto [u,v,w]=pos(i);
            a |= 1<<(9*v+3*w+u);
            b |= 1<<(9*v+3*u+w);
            c |= 1<<(26-i);
            x &= x-1;
        }
        for (int t : {a,b,c}) if (group.insert(t).second) todo.push_back(t);
    }
    return group;
}

// Index planar ideals by boundary paths. For decreasing heights h[y],
// the y-th largest set bit is at h[y]+N-1-y. A 10 -> 01 swap drops a corner.
template<int N> struct Layers {
    struct Edge { uint16_t big,small; };
    vector<Edge> moves[N*N];
    int size=0;
    Layers() {
        vector<int> id(1<<(2*N),-1);
        for (int b=0; b<int(id.size()); ++b) {
            if (__builtin_popcount(b)!=N) continue;
            int i=size++;
            id[b]=i;
            int y=0;
            for (int p=2*N-1; p>=0; --p) if ((b>>p)&1) {
                int z=p-N+y;
                if (z>=0 && !((b>>(p-1))&1)) {
                    int j=id[b-(1<<(p-1))];
                    require(j>=0 && j<i && i<65536);
                    moves[y*N+z].push_back({uint16_t(i),uint16_t(j)});
                }
                ++y;
            }
        }
        require(uint64_t(size)*Q<UINT32_MAX);
    }
    int count(int high, int low=FULL) const {
        vector<uint32_t> dp(size);
        dp[0]=1;
        constexpr int n=N/3;
        for (int x=N-1; x>=0; --x) {
            // Zeta over prior planar ideals contained in the new one.
            for (const auto& list : moves)
                for (auto e : list) dp[e.big]+=dp[e.small];
            // Every unavailable maximal corner must be present already.
            // Descending order avoids requiring a newly exposed corner.
            for (int p=N*N-1; p>=0; --p) {
                int y=p/N,z=p%N;
                if (((high>>(9*(x/n)+3*(y/n)+z/n))&1) &&
                    ((low>>(9*(x%3)+3*(y%3)+z%3))&1)) continue;
                for (auto e : moves[p]) {
                    if (dp[e.big]<dp[e.small]) throw logic_error("negative layer count");
                    dp[e.big]-=dp[e.small];
                }
            }
            for (auto& v : dp) v%=Q;
        }
        return accumulate(dp.begin(),dp.end(),uint32_t(0))%Q;
    }
};
bool passes(int next, int previous, int modulus=243) {
    return (next-previous*previous*previous)%modulus==0;
}
struct Row { int m,weight,a,b,c=-1,d=-1,e=-1,u=-1; };

int main() {
    auto masks=candidates();
    Layers<3> small;
    Layers<6> mid;
    Layers<9> large;
    require(large.size==48620 && large.count(FULL)==9989);
    vector<Row> rows;
    set<int> expanded;
    for (int m : masks) if (!expanded.count(m)) {
        auto g=images(m);
        require(m==*g.begin());
        expanded.insert(g.begin(),g.end());
        int a=small.count(m);
        require(passes(a,2));
        rows.push_back({m,int(g.size()),a,0});
    }
    require(vector<int>(expanded.begin(),expanded.end())==masks);
    require(masks.size()==148202 && rows.size()==12542);
    #ifdef _OPENMP
    #pragma omp parallel for schedule(dynamic,8)
    #endif
    for (int i=0; i<int(rows.size()); ++i) {
        auto& r=rows[i];
        r.b=mid.count(r.m);
        if (passes(r.b,20)) r.c=large.count(r.m);
        r.d=mid.count(FULL,r.m);
        if (passes(r.d,20)) r.e=large.count(FULL,r.m);
        r.u=large.count(r.m,r.m);
    }
    set<int> universal,fine,unit;
    int b2=0,f2=0;
    cout << "mask,orbit,seed1,block2,block3,cell2,cell3,unit_depth2\n";
    for (auto r : rows) {
        auto g=images(r.m);
        if (r.c>=0) {
            b2+=r.weight;
            if (passes(r.c,980)) universal.insert(g.begin(),g.end());
        }
        if (r.e>=0) {
            f2+=r.weight;
            if (passes(r.e,980)) fine.insert(g.begin(),g.end());
        }
        if (passes(r.u,r.a,Q)) unit.insert(g.begin(),g.end());
        cout<<r.m<<','<<r.weight<<','<<r.a<<','<<r.b<<','<<r.c<<','
            <<r.d<<','<<r.e<<','<<r.u<<'\n';
    }
    set<int> expected{FULL};
    for (int i=0;i<27;++i) for (int j=i+1;j<27;++j) for (int k=j+1;k<27;++k)
        if (!(conflicts[i] & ((1<<j)|(1<<k))) && !(conflicts[j] & (1<<k)))
            expected.insert((1<<i)|(1<<j)|(1<<k));
    require(b2==1107 && f2==763 && universal==expected && fine==set<int>{FULL});
    for (int m : {12052722,64449493}) {
        auto g=images(m);
        expected.insert(g.begin(),g.end());
    }
    require(unit==expected && unit.size()==375);
    int symmetric=0;
    for (int m : unit) {
        bool even=true;
        for (int i=0;i<27;++i) even &= ((m>>i)&1)==((m>>(26-i))&1);
        if (even) ++symmetric;
    }
    require(symmetric==7);
    cerr << "Block " << universal.size() << ", cell " << fine.size()
         << ", unit through depth 2 " << unit.size()
         << ", centrally symmetric among those " << symmetric << ". Audit passed.\n";
}
