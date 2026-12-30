// Self-contained exact search. See related-results/TernaryMasks.md.
// g++ -O3 -std=c++17 ternary_masks.cpp -o masks
// ./masks > ternary_masks.csv    (progress and totals on stderr)
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>
using namespace std;
using Mask = unsigned;
using Count = unsigned __int128;
constexpr Mask ALL = (1u<<27)-1;
void check(bool ok) {
    if (!ok) throw logic_error("verification failed");
}
string decimal(Count n) {
    return (n < 10 ? "" : decimal(n/10)) + char('0'+n%10);
}
bool pass(Count next, Count old, unsigned modulus = 243) {
    return next % modulus == old*old*old % modulus;
}
int bit(int x, int y, int z) { return 9*x+3*y+z; }

vector<Mask> antichains() {
    vector<Mask> a{0};
    for (int i=0; i<27; ++i) {
        Mask lower = 0;
        for (int j=0; j<i; ++j)
            if (j/9<=i/9 && j/3%3<=i/3%3 && j%3<=i%3)
                lower |= 1u<<j;
        for (int k=int(a.size())-1; k>=0; --k)
            if (!(a[k]&lower)) a.push_back(a[k] | (1u<<i));
    }
    return a;
}

// Only coordinate permutations and simultaneous reversal preserve the
// order or its dual among the geometric cube symmetries.
set<Mask> orbit(Mask m) {
    array<int,3> p{0,1,2};
    set<Mask> images;
    do {
        Mask s=0, rev=0;
        for (int i=0; i<27; ++i) if ((m>>i)&1u) {
            int a[] = {i/9,i/3%3,i%3};
            int j = bit(a[p[0]],a[p[1]],a[p[2]]);
            s |= 1u<<j;
            rev |= 1u<<(26-j);
        }
        images.insert(s);
        images.insert(rev);
    } while (next_permutation(p.begin(),p.end()));
    return images;
}
struct Row {
    Mask mask;
    int orbit_size, first;
    Count b2=0, b3=0, f2=0, f3=0;
};

vector<Row> screen(const vector<Mask>& a) {
    map<Mask,int> coeff;
    for (Mask s : a) {
        int k = __builtin_popcount(s);
        check(k<=7);
        for (Mask t=s; ; t=(t-1)&s) {
            coeff[t] += 1<<(7-k);
            if (!t) break;
        }
    }
    int mass = 0;
    for (auto kv : coeff) mass += kv.second;
    check(a.size()==980 && coeff.size()==980 && mass==125440);
    cerr << "Walsh support " << coeff.size() << ", scaled mass " << mass << '\n';

    // Fix the 12 high deletion bits. Transform the remaining 15 at once.
    constexpr int B=15, L=1<<B;
    vector<int> f(L);
    vector<Row> rows;
    map<int,int> labelled, classes, weights;
    for (unsigned h=0; h<(1u<<(27-B)); ++h) {
        fill(f.begin(),f.end(),0);
        for (auto [t,c] : coeff)
            f[t&(L-1)] += __builtin_parity((t>>B)&h) ? -c : c;
        for (int d=1; d<L; d*=2)
            for (int i=0; i<L; i+=2*d)
                for (int j=i; j<i+d; ++j) {
                    int u=f[j], v=f[j+d];
                    f[j]=u+v;
                    f[j+d]=u-v;
                }
        for (int j=0; j<L; ++j) {
            check(f[j]>=128 && f[j]<=mass && f[j]%128==0);
            int n=f[j]/128;
            if (n%243!=8) continue;
            Mask m=ALL ^ ((h<<B)|unsigned(j));
            ++labelled[n];
            auto images=orbit(m);
            if (m!=*images.begin()) continue;
            ++classes[n];
            weights[n] += images.size();
            rows.push_back({m,int(images.size()),n});
        }
    }
    check(labelled==weights);
    for (auto [n,total] : labelled)
        cerr << "I1=" << n << " labels=" << total << " orbits=" << classes[n] << '\n';
    reverse(rows.begin(),rows.end());
    return rows;
}

// Antichain sweep in descending (z,x,y) order. Track the planar downset
// of previous projections by its weakly decreasing column heights.
template<int N> struct Sweep {
    using Profile = array<int,N>;
    vector<Profile> states;
    vector<pair<int,int>> moves[N*N];

    void generate(Profile& h, int x, int upper) {
        if (x==N) { states.push_back(h); return; }
        for (int y=0; y<=upper; ++y) {
            h[x]=y;
            generate(h,x+1,y);
        }
    }
    Sweep() {
        Profile h{};
        generate(h,0,N);
        map<Profile,int> id;
        for (int i=0; i<int(states.size()); ++i) id[states[i]]=i;
        for (int x=0; x<N; ++x)
            for (int y=0; y<N; ++y)
                for (int i=0; i<int(states.size()); ++i) {
                    auto k=states[i];
                    if (k[x]>y) continue;
                    for (int t=0; t<=x; ++t) k[t]=max(k[t],y+1);
                    moves[x*N+y].emplace_back(i,id.at(k));
                }
    }
    // coarse controls whole blocks, fine controls the low digit.
    Count count(Mask coarse, Mask fine=ALL) const {
        vector<Count> dp(states.size());
        dp[0]=1;
        constexpr int n=N/3;
        for (int z=N-1; z>=0; --z)
            for (int i=N*N-1; i>=0; --i) {
                int x=i/N, y=i%N;
                if (!(coarse>>bit(x/n,y/n,z/n)&1u)) continue;
                if (!(fine>>bit(x%3,y%3,z%3)&1u)) continue;
                // Destinations contain (x,y), sources do not. Skips stay put.
                for (auto [from,to] : moves[i]) dp[to]+=dp[from];
            }
        return accumulate(dp.begin(),dp.end(),Count(0));
    }
};
void report(const string& name, const vector<Row>& rows) {
    int labels=0;
    for (const Row& r : rows) labels+=r.orbit_size;
    cerr << name << " labels=" << labels << " orbits=" << rows.size() << '\n';
}

int main(int argc, char** argv) {
    bool all = argc==2 && string(argv[1])=="--all";
    check(argc==1 || all);
    const auto a=antichains();
    auto rows=screen(a);
    report("n=1",rows);
    Sweep<3> small;
    Sweep<6> mid;
    Sweep<9> large;
    check(small.count(ALL)==980 && mid.count(ALL)==1478619421136ULL);
    check(decimal(large.count(ALL))=="3120344782196754906063540800");
    vector<Row> block2,block3,cell2,cell3;
    set<Mask> predicted{ALL}, observed;
    for (Mask m : a)
        if (__builtin_popcount(m)==3) predicted.insert(m);
    cout << "mask,orbit,seed1,block2,block3,cell2,cell3\n";
    for (auto r : rows) {
        const Mask m=r.mask;
        check(small.count(m)==unsigned(r.first));
        r.b2=mid.count(m);
        r.f2=mid.count(ALL,m);
        if (pass(r.b2,20)) {
            block2.push_back(r);
            r.b3=large.count(m);
            if (pass(r.b3,980)) {
                block3.push_back(r);
                auto images=orbit(m);
                observed.insert(images.begin(),images.end());
            }
        }
        if (pass(r.f2,20)) {
            cell2.push_back(r);
            r.f3=large.count(ALL,m);
            if (pass(r.f3,980)) cell3.push_back(r);
        }
        if (all || r.b3 || r.f3)
            cout << m << ',' << r.orbit_size << ',' << r.first << ','
                 << decimal(r.b2) << ',' << (r.b3 ? decimal(r.b3) : "") << ','
                 << decimal(r.f2) << ',' << (r.f3 ? decimal(r.f3) : "") << '\n';
    }
    report("block n=1,2",block2);
    report("block n=1,2,3",block3);
    report("cell n=1,2",cell2);
    report("cell n=1,2,3",cell3);
    check(observed==predicted && observed.size()==351);
    check(cell3.size()==1 && cell3.front().mask==ALL);
    Mask sponge=0;
    for (int i=0; i<27; ++i)
        if ((i/9==1)+(i/3%3==1)+(i%3==1)<=1) sponge|=1u<<i;
    check(small.count(sponge)==274 && large.count(sponge,sponge)==3537673717008693326ULL);
    // Directly verify the two additional unit-seed orbits found by the audit.
    for (Mask m : {12052722u,64449493u}) {
        auto level2=large.count(m,m), seed2=mid.count(m);
        check(small.count(m)==251 && pass(level2,251,19683) && !pass(seed2,20));
        cerr << "mask=" << m << " orbit=" << orbit(m).size()
             << " unit depth 2=" << decimal(level2) << " block n=2=" << decimal(seed2)
             << " residual=" << int((seed2+243-8000%243)%243) << '\n';
    }
    cerr << "All checks passed.\n";
}
