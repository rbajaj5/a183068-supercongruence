// Retrieval and exact three-view rank aggregation for the budget experiment.
// Build with g++ -std=c++17 -O3 -ffp-contract=off -fPIC -shared.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <limits>
#include <vector>

namespace {
double distance2(const double *x, const double *y) {
    const double dx = x[0] - y[0], dy = x[1] - y[1];
    return dx * dx + dy * dy;
}

struct Three {
    static constexpr double inf = std::numeric_limits<double>::infinity();
    int id[3] = {-1, -1, -1};
    double d[3] = {inf, inf, inf};

    // Break equal-distance comparisons by database ID, even when the
    // candidates arrive in random order.
    bool add(int i, double x) {
        if (x > d[2] || (x == d[2] && i >= id[2])) return false;
        int k = 2;
        while (k && (x < d[k-1] || (x == d[k-1] && i < id[k-1]))) {
            id[k] = id[k-1];
            d[k] = d[k-1];
            --k;
        }
        id[k] = i;
        d[k] = x;
        return true;
    }
};

// Shortlist IDs are sorted, so equal distances vote for the earlier ID.
// Return a mask of the top three shortlist positions.
unsigned kemeny(const double d[3][9], int m) {
    if (m == 3) return 7;
    int wins[9] = {};
    uint8_t w[9][9] = {};
    for (int i = 0; i < m; ++i) {
        for (int j = i+1; j < m; ++j) {
            int v = (d[0][i] <= d[0][j]) + (d[1][i] <= d[1][j]) + (d[2][i] <= d[2][j]);
            w[i][j] = v;
            w[j][i] = 3 - v;
            ++wins[v >= 2 ? i : j];
        }
    }
    // Distinct win counts must be 0,...,m-1. Remove the majority winner
    // (m-1 wins) repeatedly: the majority order then attains every
    // pairwise minimum simultaneously and is unique.
    unsigned degrees = 0, top = 0;
    for (int i = 0; i < m; ++i) {
        degrees |= 1u << wins[i];
        if (wins[i] >= m-3) top |= 1u << i;
    }
    const unsigned limit = 1u << m;
    if (degrees == limit-1) return top;

    // Cyclic majority. Putting i last after S incurs sum_{j in S} w[i][j].
    // All counts fit in a byte: at most 3 * C(9,2) disagreements.
    uint8_t added[9][512], cost[512], last[512];
    for (int i = 0; i < m; ++i) {
        added[i][0] = 0;
        for (unsigned s = 1; s < limit; ++s)
            added[i][s] = added[i][s & (s-1)] + w[i][__builtin_ctz(s)];
    }
    cost[0] = 0;
    for (unsigned s = 1; s < limit; ++s) {
        int best = 109;
        for (unsigned bits = s; bits; bits &= bits-1) {
            const int i = __builtin_ctz(bits);  // ascending IDs
            const unsigned rest = s ^ (1u << i);
            const int value = cost[rest] + added[i][rest];
            if (value < best) {  // preserve the pilot's smallest-last tie rule
                best = value;
                last[s] = i;
            }
        }
        cost[s] = best;
    }
    unsigned s = limit-1;
    for (int k = m; k > 3; --k) s ^= 1u << last[s];
    return s;
}

int hit(int id, const int32_t *truth) {
    return id == truth[0] || id == truth[1] || id == truth[2];
}

void evaluate(const Three best[3], const double *data, const double *v,
              const int32_t *truth, int32_t *out) {
    int ids[9], n = 0;
    for (int j = 0; j < 3; ++j)
        for (int id : best[j].id) ids[n++] = id;
    std::sort(ids, ids+n);
    const int m = std::unique(ids, ids+n) - ids;
    double med[2], mean[2], d[3][9];
    for (int j = 0; j < 2; ++j) {
        double x[] = {v[j], v[j+2], v[j+4]};
        mean[j] = (x[0] + x[1] + x[2]) / 3;
        std::sort(x, x+3);
        med[j] = x[1];
    }
    Three by_median, by_mean;
    for (int i = 0; i < m; ++i) {
        const double *p = data + 2*ids[i];
        for (int j = 0; j < 3; ++j) d[j][i] = distance2(p, v + 2*j);
        by_median.add(ids[i], distance2(p, med));
        by_mean.add(ids[i], distance2(p, mean));
    }
    const unsigned chosen = kemeny(d, m);
    out[1] = out[2] = out[3] = out[4] = 0;
    for (int i = 0; i < m; ++i) {
        const int h = hit(ids[i], truth);
        out[1] += h;
        if (chosen & (1u << i)) out[2] += h;
    }
    for (int i : by_median.id) out[3] += hit(i, truth);
    for (int i : by_mean.id) out[4] += hit(i, truth);
}
}  // namespace

// Row-major arrays. Inputs: strictly increasing budgets[J] >= 3, data[n,2],
// views[q,3,2], truth[q,3], assignment[n] onto occupied buckets 0,...,a-1,
// per-view nearest occupied buckets probes[q,3,L], priority[q,n].
// Outputs: out[q,J,7] = candidate, shortlist, Kemeny, median and mean hits,
// layers, and distinct buckets visited. Optional trace[q,budgets[J-1]]
// stores the nested candidate order. Optional scans[q,J] counts all IDs
// encountered up through the full final layer. Return 1 for insufficient
// layers (discard partial output), -1 for invalid inputs or 0 on success.
extern "C" int score(int n, int q, int a, int L, int J, const int32_t *budgets,
                     const double *data, const double *views, const int32_t *truth,
                     const int32_t *assignment, const int32_t *probes,
                     const uint64_t *priority, int32_t *out, int32_t *trace,
                     int32_t *scans) {
    if (n < 3 || q < 1 || a < 1 || a > n || L < 1 || L > a || J < 1 ||
        !budgets || !data || !views || !truth || !assignment || !probes ||
        !priority || !out || budgets[0] < 3 || budgets[J-1] > n) return -1;
    for (int j = 1; j < J; ++j) if (budgets[j] <= budgets[j-1]) return -1;
    std::vector<std::vector<int>> buckets(a);
    for (int i = 0; i < n; ++i) {
        if (assignment[i] < 0 || assignment[i] >= a) return -1;
        buckets[assignment[i]].push_back(i);
    }
    for (const auto &b : buckets) if (b.empty()) return -1;
    std::vector<int> seen(a, -1), layer;
    layer.reserve(n);
    for (int t = 0; t < q; ++t, views += 6, truth += 3, priority += n, probes += 3*L) {
        Three best[3];
        bool changed = true;
        int j = 0, used = 0, visited = 0, hits = 0, scanned = 0;
        for (int r = 0; r < L && j < J; ++r) {
            layer.clear();
            for (int k = 0; k < 3; ++k) {
                const int b = probes[k*L + r];
                if (b < 0 || b >= a) return -1;
                if (seen[b] == t) continue;
                seen[b] = t;
                ++visited;
                layer.insert(layer.end(), buckets[b].begin(), buckets[b].end());
            }
            // Assignment partitions the database. Visiting each bucket at
            // most once ensures each prefix consists of distinct IDs.
            scanned += int(layer.size());
            auto before = [&](int x, int y) {
                return priority[x] == priority[y] ? x < y : priority[x] < priority[y];
            };
            const int remaining = budgets[J-1] - used;
            if (int(layer.size()) > remaining) {
                std::nth_element(layer.begin(), layer.begin()+remaining, layer.end(), before);
                layer.resize(remaining);
            }
            std::sort(layer.begin(), layer.end(), before);
            for (int id : layer) {
                if (trace) *trace++ = id;
                for (int k = 0; k < 3; ++k)
                    changed |= best[k].add(id, distance2(data + 2*id, views + 2*k));
                hits += hit(id, truth);
                if (++used != budgets[j]) continue;
                out[0] = hits;
                if (changed) evaluate(best, data, views, truth, out);
                else std::copy_n(out-7+1, 4, out+1);  // same three top lists
                changed = false;
                out[5] = r + 1;
                out[6] = visited;
                if (scans) *scans++ = scanned;
                out += 7;
                ++j;
            }
        }
        if (j < J) return 1;
    }
    return 0;
}
