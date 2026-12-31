// Generate the occupied part of an orbit-label permutation in each stratum.
// Equivalent to drawing balls without replacement from an urn. The unoccupied
// sites contribute to the urn but need not be materialized in the output.
#include <random>
#include <cstdint>
#include <algorithm>
#include <numeric>
extern "C" void urn(int seed, int B,int K, int G,const int *groups,float *arr){
    #pragma omp parallel for schedule(static)
    for(int g=0;g<G;g++){
        const int *u=groups+4*g;
        int start=u[0], count=u[1], size=u[2], successes=u[3];
        std::mt19937 rng{static_cast<unsigned>(seed+g)};
        for(int j=0;j<B;j++){
            int rem=successes;
            for(int i=0;i<count;i++){
                bool label=(std::uniform_int_distribution<int>(0,size-i-1)(rng)<rem);
                arr[(size_t)(start+i)*B+j]=label;
                rem-=label;
            }
        }
    }
}
