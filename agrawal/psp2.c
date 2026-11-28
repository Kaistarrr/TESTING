// base-2 Fermat pseudoprimes in [lo,hi), Montgomery arithmetic (n odd, n < 2^63)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128;
static inline uint64_t inv64(uint64_t n){uint64_t x=n;for(int i=0;i<5;i++)x*=2-n*x;return x;} // n^-1 mod 2^64
static inline uint64_t redc(u128 T,uint64_t n,uint64_t ninv){uint64_t m=(uint64_t)T*(-ninv);u128 t=(T+(u128)m*n)>>64;return t>=n?t-n:t;}
static int fermat2(uint64_t n){ // returns 2^(n-1) mod n == 1
  uint64_t ninv=inv64(n); uint64_t r1=(uint64_t)(((u128)1<<64)%n); // R mod n
  uint64_t x=r1, two=(uint64_t)(((u128)r1*2)%n); uint64_t e=n-1; int b=63-__builtin_clzll(e);
  for(int i=b;i>=0;i--){x=redc((u128)x*x,n,ninv); if((e>>i)&1){x=redc((u128)x*two,n,ninv);}}
  return redc(x,n,ninv)==1;}
static uint64_t mulmod(uint64_t a,uint64_t b,uint64_t m){return (u128)a*b%m;}
static uint64_t powmod(uint64_t a,uint64_t e,uint64_t m){uint64_t r=1%m;a%=m;while(e){if(e&1)r=mulmod(r,a,m);a=mulmod(a,a,m);e>>=1;}return r;}
static int is_prime(uint64_t n){static const uint64_t P[]={2,3,5,7,11,13,17,19,23,29,31,37};
  for(int i=0;i<12;i++){if(n%P[i]==0)return n==P[i];}
  uint64_t d=n-1;int s=0;while(!(d&1)){d>>=1;s++;}
  for(int i=0;i<12;i++){uint64_t x=powmod(P[i],d,n);if(x==1||x==n-1)continue;int ok=0;
    for(int j=1;j<s;j++){x=mulmod(x,x,n);if(x==n-1){ok=1;break;}} if(!ok)return 0;}
  return 1;}
int main(int c,char**v){uint64_t lo=strtoull(v[1],0,10),hi=strtoull(v[2],0,10);if(!(lo&1))lo++; if(lo<5)lo=5;
  setvbuf(stdout,NULL,_IOLBF,0);
  for(uint64_t n=lo;n<hi;n+=2){ if(fermat2(n) && !is_prime(n)) printf("%llu\n",(unsigned long long)n);}
  fprintf(stderr,"DONE %llu %llu\n",(unsigned long long)lo,(unsigned long long)hi); return 0;}
