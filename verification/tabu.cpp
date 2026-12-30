#include <algorithm>
#include <bit>
#include <iostream>
#include <cstdint>
using namespace std;
using M=uint64_t;
M rngstate;
unsigned rnd(){rngstate^=rngstate<<13;rngstate^=rngstate>>7;rngstate^=rngstate<<17;return rngstate>>18;}
M neigh[64],classes[18],B[64];
int color[64],until[64][18],gen[24],d,k,n;
inline int price(int v,int x){
 M same=neigh[v]&classes[x];
 int cost=3*popcount(same);
 M rem=neigh[v]&~same;
 while(rem){
  int b=color[countr_zero(rem)];
  M starts=rem&classes[b];rem^=starts;
  if(!(starts&(starts-1)))continue;
  M avail=(classes[b]|classes[x])&~B[v];
  while(starts){
   M frontier=starts&-starts;starts^=frontier;avail^=frontier;
   bool odd=false;
   while(frontier&&starts){
    M next=0;
    while(frontier){next|=neigh[countr_zero(frontier)];frontier&=frontier-1;}
    frontier=next&avail&classes[odd?b:x];avail^=frontier;odd=!odd;
    M hit=frontier&starts;cost+=2*popcount(hit);starts^=hit;
   }
  }
 }
 return cost;
}
int main(int argc,char**argv){
 d=atoi(argv[1]);k=atoi(argv[2]);int r=atoi(argv[3]);n=1<<r;rngstate=stoull(argv[4]);
 const int runs=atoi(argv[5]),steps=atoi(argv[6]);
 if(d>20||d>=n||r>6||k>16||!rngstate)return 2;
 int global=10000;
 for(int trial=0;trial<runs;trial++){
  for(int i=0;i<d;i++){
   if(i<r)gen[i]=1<<i;
   else if(argc>7)gen[i]=atoi(argv[7+i-r]);
   else do{gen[i]=1+rnd()%(n-1);}while(find(gen,gen+i,gen[i])!=gen+i);
  }
  fill(classes,classes+k,0);
  for(int v=0;v<n;v++){
   B[v]=M(1)<<v;neigh[v]=0;
   for(int i=0;i<d;i++)neigh[v]|=M(1)<<(v^gen[i]);
   classes[color[v]=rnd()%k]|=B[v];
   fill(until[v],until[v]+k,0);
  }
  int energy=0,low=10000;
  for(int t=0;t<steps;t++){
   int best=999,p=-1,z=-1,ties=0;
   bool noise=rnd()%20==0;
   int sum=0;
   for(int v=0;v<n;v++){
    int a=price(v,color[v]);sum+=a;
    if(!a)continue;
    for(int x=0;x<k;x++)if(x!=color[v]){
     int delta=price(v,x)-a;
     if(until[v][x]>t&&energy+delta>=low)continue;
     int rank=delta+(noise?int(rnd()%6):0);
     if(rank<best){best=rank;ties=0;}
     if(rank==best&&rnd()%(++ties)==0){p=v;z=x;}
    }
   }
   if(sum<global){
    global=sum;cerr<<"trial "<<trial<<" step "<<t<<" bad "<<sum<<" generators";
    for(int j=0;j<d;j++)cerr<<" "<<gen[j];cerr<<"\n";
    if(!sum){
     for(int x=0;x<(1<<d);x++){
      int v=0;for(int i=0;i<d;i++)if(x>>i&1)v^=gen[i];
      cout<<color[v]<<(x+1==(1<<d)?'\n':' ');
     }return 0;
    }
   }
   low=min(low,energy);
   if(p<0){p=rnd()%n;z=(color[p]+1+rnd()%(k-1))%k;}
   energy+=price(p,z)-price(p,color[p]);
   until[p][color[p]]=t+3+rnd()%8;
   classes[color[p]]^=B[p];classes[color[p]=z]|=B[p];
  }
 }
 return 1;
}
