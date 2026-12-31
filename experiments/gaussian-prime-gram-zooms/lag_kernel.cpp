// Row tiles bound memory. All lags share a single inverse-eigenvalue join.
#include <algorithm>
#include <cstdint>
#include <cstddef>
extern "C" void ghosts(int first, int stop, int n, int k,
    const int *rp, const int *col, const int64_t *a,
    const int *cp, const int *row, const int64_t *b, const int *mate,
    const double *trace, double *out) {
    #pragma omp parallel for schedule(dynamic, 2)
    for (int i=first; i<stop; ++i) {
        for (int z=rp[i]; z<rp[i+1]; ++z) {
            const int m=mate[col[z]];
            const double *t=trace+size_t(m)*k;
            for (int y=cp[m]; y<cp[m+1]; ++y) {
                const int j=row[y];
                const double weight=double(a[z]*b[y]);
                double *q=out+(size_t(i-first)*n+j)*k;
                #pragma omp simd
                for(int u=0;u<k;++u) q[u]+=weight*t[u];
            }
        }
    }
}

// Direct real covariance. Weight the left histogram with the angle formula
// before contraction. Traverse primes in descending order. No tensor join.
extern "C" void contract(int first, int stop, int n, int k,
    const int *rp, const int *col, const int64_t *a,
    const int *cp, const int *row, const int64_t *b,
    const double *weights, double *out) {
    #pragma omp parallel for schedule(dynamic, 2)
    for (int i=first; i<stop; ++i) {
        double tmp[32];
        for (int z=rp[i+1]-1; z>=rp[i]; --z) {
            const int p=col[z];
            for(int l=0;l<k;++l) tmp[l]=double(a[z])*weights[size_t(p)*k+l];
            for (int y=cp[p+1]-1;y>=cp[p];--y) {
                double *d=out+(size_t(i-first)*n+row[y])*k;
                #pragma omp simd
                for(int l=0;l<k;++l) d[l]+=tmp[l]*double(b[y]);
            }
        }
    }
}
