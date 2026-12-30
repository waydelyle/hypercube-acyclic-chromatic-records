#include <algorithm>
#include <bit>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
// Cube quotients with distinct nonzero coordinate images. Energy = cycle rank
// or alternating paths, plus a penalty for monochromatic edges.
uint64_t seed;
unsigned rng(){seed^=seed<<13; seed^=seed>>7; seed^=seed<<17;return seed>>16;}
int n,d,k,cols[20],c[2048],adj[2048][20],cnt[2048][20],vis[2048],qs[2048],stamp;
bool star;
int cost(int v,int col){
 int e=cnt[v][col]*3;
 if(star){
  // Count each alternating path containing v, including walks round a square.
  for(int i=0;i<d;i++){
   int w=adj[v][i],b=c[w]; if(b==col)continue;
   int f=cnt[w][col]-(c[v]==col);
   if(!f)continue;
   e+=f*(cnt[v][b]-1);
   for(int j=0;j<d;j++){
    int z=adj[w][j];if(z!=v&&c[z]==col)e+=cnt[z][b]-1;
   }
  }
  return e;
 }
 for(int i=0;i<d;i++){
  int w=adj[v][i],b=c[w]; if(b==col||cnt[v][b]<2)continue;
  bool first=true;
  for(int j=0;j<i;j++)if(c[adj[v][j]]==b){first=false;break;}
  if(!first)continue;
  ++stamp;vis[v]=stamp;
  for(int j=i;j<d;j++){
   int y=adj[v][j];if(c[y]!=b)continue;
   if(vis[y]==stamp){e++;continue;}
   int h=0,t=1;qs[0]=y;vis[y]=stamp;
   while(h<t){
    int x=qs[h++],wanted=c[x]==b?col:b;
    for(int r=0;r<d;r++){
     int a=adj[x][r];
     if(vis[a]!=stamp&&c[a]==wanted){vis[a]=stamp;qs[t++]=a;}
    }
   }
  }
 }
 return e;
}
void setcolor(int v,int x){
 for(int i=0;i<d;i++){int w=adj[v][i];cnt[w][c[v]]--;cnt[w][x]++;}
 c[v]=x;
}
int main(int argc,char**argv){
 if(argc!=8)return 2;
 star=string(argv[1])=="star";d=atoi(argv[2]); k=atoi(argv[3]);int r=atoi(argv[4]); n=1<<r;
 seed=stoull(argv[5]);int runs=atoi(argv[6]),steps=atoi(argv[7]);
 if(d>16||r>11||r>d||d>=n||k>16||k<2||!seed)return 2;
 int best=1000000;
 for(int run=0;run<runs;run++){
  for(int i=0;i<d;i++){
   if(i<r)cols[i]=1<<i;
   else do{cols[i]=1+rng()%(n-1);}while(find(cols,cols+i,cols[i])!=cols+i || (run%2==0&&n/2>=d&&popcount((unsigned)cols[i])%2==0));
  }
  for(int v=0;v<n;v++){
   fill(cnt[v],cnt[v]+k+1,0);cnt[v][k]=d;c[v]=k;
   for(int i=0;i<d;i++)adj[v][i]=v^cols[i];
  }
  int en=0;
  for(int v=0;v<n;v++){
   int x=rng()%k;setcolor(v,x);
  }
  // Sum of deletion costs is zero iff valid. Track changes from arbitrary origin.
  int bad=0;
  for(int v=0;v<n;v++)bad+=cost(v,c[v]);
  int minen=1,prev=-1;
  for(int s=0;s<steps;s++){
   if(en<minen||s%2000==0){
    minen=min(minen,en);bad=0;
    for(int v=0;v<n;v++)bad+=cost(v,c[v]);
    if(bad<best){
     best=bad;cerr<<"run "<<run<<" step "<<s<<" deletion_sum "<<bad<<" generators";for(int i=0;i<d;i++)cerr<<" "<<cols[i];cerr<<"\n";
     if(!bad){
      for(int x=0;x<(1<<d);x++){
       int y=0;for(int j=0;j<d;j++)if(x>>j&1)y^=cols[j];
       cout<<c[y]<<(x+1==(1<<d)?'\n':' ');
      }return 0;
     }
    }
   }
   int v=rng()%n;
   int old=c[v],a=cost(v,old);
   if(!a&&(rng()%4))continue;
   int x=(old+1+rng()%(k-1))%k;
   int diff=cost(v,x)-a;
   double T=(star?1.25:0.64)*exp(-2.65*s/steps);
   if(diff<=0||rng()*0x1p-32<exp(-diff/T)){en+=diff;setcolor(v,x);}
  }
 }
 return 1;
}
