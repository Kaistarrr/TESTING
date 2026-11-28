// Incremental weighted local search (PAWS-style) with tabu, for distinct coverings.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
static uint64_t rs; static inline uint64_t rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
int L,m,K,D[512],A[512],off[513]; int *cov,*cx; long long *w,*mk,brk[512]; unsigned short *xm; long long tabu[512];
static inline void uncov_add(int x,long long v){ unsigned short*r=xm+(size_t)x*K; for(int j=0;j<K;j++) mk[off[j]+r[j]]+=v; }
void rem(int i){int d=D[i]; for(int x=A[i];x<L;x+=d){ cov[x]--; cx[x]^=i; if(cov[x]==0){brk[i]-=w[x]; uncov_add(x,w[x]);} else if(cov[x]==1){brk[cx[x]]+=w[x];} }}
void add(int i,int b){int d=D[i]; A[i]=b; for(int x=b;x<L;x+=d){ if(cov[x]==0){uncov_add(x,-w[x]); brk[i]+=w[x];} else if(cov[x]==1){brk[cx[x]]-=w[x];} cov[x]++; cx[x]^=i; }}
int main(int argc,char**argv){
  L=atoi(argv[1]); m=atoi(argv[2]); rs=strtoull(argv[3],0,10)*2654435761ULL+12345; double tlim=atof(argv[4]);
  int tenure = argc>5?atoi(argv[5]):10; double psmooth = argc>6?atof(argv[6]):0.05;
  for(int d=m;d<=L;d++) if(L%d==0) D[K++]=d;
  off[0]=0; for(int i=0;i<K;i++) off[i+1]=off[i]+D[i];
  cov=calloc(L,sizeof(int)); cx=calloc(L,sizeof(int)); w=malloc(L*sizeof(long long)); mk=calloc(off[K],sizeof(long long));
  xm=malloc((size_t)L*K*sizeof(unsigned short)); for(int x=0;x<L;x++) for(int j=0;j<K;j++) xm[(size_t)x*K+j]=x%D[j];
  for(int x=0;x<L;x++){w[x]=1; uncov_add(x,1);}
  for(int i=0;i<K;i++){ add(i, rnd()%D[i]); }
  int best=1<<30; clock_t t0=clock(); long long it=0;
  while(1){
    it++;
    long long bd=-(1LL<<62); int bi=-1,bb=-1,ties=0;
    for(int i=0;i<K;i++){ if(tabu[i]>it) continue; long long base=-brk[i]; long long*row=mk+off[i];
      for(int b=0;b<D[i];b++){ if(b==A[i]) continue; long long dl=row[b]+base;
        if(dl>bd){bd=dl;bi=i;bb=b;ties=1;} else if(dl==bd && (rnd()%(++ties))==0){bi=i;bb=b;} } }
    if(bd>0){ rem(bi); add(bi,bb); tabu[bi]=it+tenure; }
    else {
      // local minimum: increase weights of uncovered points; occasionally smooth
      for(int x=0;x<L;x++) if(cov[x]==0){ w[x]++; uncov_add(x,1); }
      if((rnd()%1000000)<psmooth*1000000){ for(int x=0;x<L;x++) if(w[x]>1){ w[x]--; if(cov[x]==0) uncov_add(x,-1); else if(cov[x]==1) brk[cx[x]]--; } }
      if(bd==0 && bi>=0 && (rnd()&1)){ rem(bi); add(bi,bb); tabu[bi]=it+tenure; }
    }
    if((it&15)==0){ int unc=0; for(int x=0;x<L;x++) if(!cov[x]) unc++;
      if(unc<best){ best=unc; double t=(double)(clock()-t0)/CLOCKS_PER_SEC;
        fprintf(stderr,"L=%d m=%d it=%lld t=%.1fs uncovered=%d\n",L,m,it,t,best);
        char fn[80]; sprintf(fn,"best_%d_m%d_s%s.txt",L,m,argv[3]); FILE*f=fopen(fn,"w"); fprintf(f,"# uncovered %d\n",best); for(int i=0;i<K;i++) fprintf(f,"%d %d\n",A[i],D[i]); fclose(f);
        if(best==0){ printf("COVER L=%d m=%d\n",L,m); for(int i=0;i<K;i++) printf("%d %d\n",A[i],D[i]); fflush(stdout); return 0; } }
      if((double)(clock()-t0)/CLOCKS_PER_SEC>tlim){ fprintf(stderr,"L=%d m=%d timeout best=%d it=%lld\n",L,m,best,it); return 1; } }
  }
}
