// V009 exact integer resource accounting; deterministic constructive allocator.
// Compile: g++ -O3 -std=c++17 model_r009.cpp -o model_r009
#include <iostream>
#include <fstream>
#include <vector>
#include <array>
#include <deque>
#include <cassert>
#include <algorithm>
#include <cstdint>
using namespace std;
constexpr int NS=48, NG=2, NA=4, NT=120, NR=4, NE=6, NP=4, NF=30;
constexpr int ON=40, END=80, CAP=36, INIT=12;
struct Store{
 deque<pair<int,int>> lots;
 int qty=0;
 Store(int life){lots.push_back({life,INIT});qty=INIT;}
 int expire(int t){int q=0;while(!lots.empty()&&lots.front().first<=t){q+=lots.front().second;lots.pop_front();}qty-=q;return q;}
 int add(int n,int expiry){int q=min(n,CAP-qty);if(q){lots.push_back({expiry,q});qty+=q;}return q;}
 void use(int n){assert(n>=0&&n<=qty);qty-=n;while(n){assert(!lots.empty());auto &p=lots.front();int q=min(n,p.second);p.second-=q;n-=q;if(!p.second)lots.pop_front();}}
};
enum {D,A,B,SA,SB,XA,XB,OA,OB,IA,IB,EA,EB,CA,CB,K,L,U,CK,CL,CU,DEL,HOST,MA,MB,ML,REMOTE,REMOTEHOST,TRANSPORT,ROOM};
struct Route{int h=-1,a=-1,b=-1,l=-1,cost=99,n=0;};
int donor(int h,const array<int,NR>& x,bool permit){
 if(x[h]>0)return h;
 if(!permit)return -1;
 int best=-1;
 for(int j=0;j<NR;j++)if(x[j]>0&&(best<0||x[j]>x[best]))best=j;
 return best;
}
bool better(const Route&a,const Route& b){
 if(a.cost!=b.cost)return a.cost<b.cost;
 if(a.n!=b.n)return a.n>b.n;
 return array<int,4>{a.h,a.a,a.b,a.l}<array<int,4>{b.h,b.a,b.b,b.l};
}
size_t inputidx(int w,int g,int a,int t,int s,int v){return (((((size_t)w*NG+g)*NA+a)*NT+t)*NR+s)*6+v;}
void scenario_inputs(const vector<uint8_t>& in,int w,int g,int a,int e,int t,int s,array<int,6>& x){
 for(int k=0;k<6;k++)x[k]=in[inputidx(w,g,a,t,s,k)];
 if(t>=ON&&t<END){
  if(e==1)x[2]=0; else if(e==2)x[3]/=2; else if(e==3)x[4]/=2; else if(e==4)x[5]/=2;
 }
}
array<int,3> diagnostic(const vector<uint8_t>& in,int w,int g,int a,int e){
 int stocksA=NR*CAP,stocksB=NR*CAP,aa=stocksA,bb=stocksB,flow=0,served=0;
 for(int t=ON;t<END;t++){
  array<int,6> sums{};
  for(int s=0;s<NR;s++){array<int,6>x;scenario_inputs(in,w,g,a,e,t,s,x);for(int j=0;j<6;j++)sums[j]+=x[j];}
  stocksA+=sums[1];stocksB+=sums[2];aa+=sums[1];bb+=sums[2];int f=min({sums[0],sums[3],sums[4],sums[5]});flow+=f;
  int delivered=min({stocksA,stocksB,f});served+=delivered;stocksA-=delivered;stocksB-=delivered;
 }
 return {served,min({48*(END-ON),aa,bb,flow}),int(served<48*(END-ON))};
}
void simulate(const vector<uint8_t>& in,int w,int g,int a,int e,int p,ofstream& raw,array<int,3> bound){
 array<Store,NR> ar={Store(20),Store(20),Store(20),Store(20)},br={Store(8),Store(8),Store(8),Store(8)};
 int shock_del=0;
 for(int t=0;t<NT;t++){
  array<array<int,NF>,NR> r{};
  array<int,NR> as{},bs{},ks{},ls{},us{},need{};
  int budget=(e==5&&t>=ON&&t<END)?6:24, original=budget;
  for(int s=0;s<NR;s++){
   array<int,6> x;scenario_inputs(in,w,g,a,e,t,s,x);
   auto &y=r[s];y[D]=x[0];need[s]=x[0];y[A]=x[1];y[B]=x[2];
   y[IA]=ar[s].qty;y[IB]=br[s].qty;
   y[XA]=ar[s].expire(t);y[XB]=br[s].expire(t);
   y[SA]=ar[s].add(x[1],t+20);y[SB]=br[s].add(x[2],t+8);
   y[OA]=x[1]-y[SA];y[OB]=x[2]-y[SB];
   as[s]=ar[s].qty;bs[s]=br[s].qty;ks[s]=y[K]=x[3];ls[s]=y[L]=x[4];us[s]=y[U]=x[5];
  }
  auto perform=[&](int origin,const Route &q){
   int h=q.h,aa=q.a,bb=q.b,ll=q.l,n=q.n;
   assert(n>0&&n<=need[origin]&&n<=as[aa]&&n<=bs[bb]&&n<=ks[h]&&n<=ls[ll]&&n<=us[h]);
   assert(q.cost==int(origin!=h)+int(aa!=h)+int(bb!=h)+int(ll!=h));assert(q.cost*n<=budget);
   as[aa]-=n;bs[bb]-=n;ks[h]-=n;ls[ll]-=n;us[h]-=n;need[origin]-=n;
   ar[aa].use(n);br[bb].use(n);
   r[aa][CA]+=n;r[bb][CB]+=n;r[h][CK]+=n;r[ll][CL]+=n;r[h][CU]+=n;r[origin][DEL]+=n;r[h][HOST]+=n;
   if(aa!=h)r[h][MA]+=n;if(bb!=h)r[h][MB]+=n;if(ll!=h)r[h][ML]+=n;
   if(origin!=h){r[origin][REMOTE]+=n;r[h][REMOTEHOST]+=n;}
   r[origin][TRANSPORT]+=q.cost*n;budget-=q.cost*n;
  };
  for(int s=0;s<NR;s++){
   int n=min({need[s],as[s],bs[s],ks[s],ls[s],us[s]});if(n>0)perform(s,{s,s,s,s,0,n});
  }
  if(p>0){
   bool moved=true;
   while(moved&&budget>0){
    moved=false;
    for(int j=0;j<NR;j++){
     int origin=(t+j)%NR;if(!need[origin])continue;Route best;
     for(int h=0;h<NR;h++){
      if(p==1&&h!=origin)continue;
      if(ks[h]<=0||us[h]<=0)continue;
      int aa=donor(h,as,true),bb=donor(h,bs,true),ll=donor(h,ls,p>=3);
      if(aa<0||bb<0||ll<0)continue;
      int cost=int(origin!=h)+int(aa!=h)+int(bb!=h)+int(ll!=h);
      int n=min({4,need[origin],as[aa],bs[bb],ks[h],ls[ll],us[h],cost?budget/cost:1000});
      if(n<=0)continue;Route q={h,aa,bb,ll,cost,n};if(best.h<0||better(q,best))best=q;
     }
     if(best.h>=0){perform(origin,best);moved=true;}
    }
   }
  }
  int del=0, produced=0, ca=0,cb=0,ck=0,cl=0,cu=0,trans=0,ship=0,ro=0,rh=0;
  array<uint8_t,NR*NF> out{};
  for(int s=0;s<NR;s++){
   auto &y=r[s];y[EA]=as[s];y[EB]=bs[s];y[ROOM]=original;
   assert(ar[s].qty==as[s]&&br[s].qty==bs[s]);
   assert(y[IA]+y[A]==y[XA]+y[OA]+y[CA]+y[EA]);assert(y[IB]+y[B]==y[XB]+y[OB]+y[CB]+y[EB]);
   assert(y[SA]+y[OA]==y[A]&&y[SB]+y[OB]==y[B]);
   assert(y[EA]>=0&&y[EA]<=CAP&&y[EB]>=0&&y[EB]<=CAP);
   assert(y[CK]<=y[K]&&y[CL]<=y[L]&&y[CU]<=y[U]&&y[DEL]<=y[D]);assert(y[CK]==y[HOST]&&y[CU]==y[HOST]);
   if(p==0){assert(y[DEL]==y[HOST]&&y[HOST]==y[CA]&&y[HOST]==y[CB]&&y[HOST]==y[CL]&&y[TRANSPORT]==0);}
   if(p<2)assert(y[REMOTE]==0);if(p<3)assert(y[ML]==0);
   del+=y[DEL];produced+=y[HOST];ca+=y[CA];cb+=y[CB];ck+=y[CK];cl+=y[CL];cu+=y[CU];
   trans+=y[TRANSPORT];ship+=y[MA]+y[MB]+y[ML];ro+=y[REMOTE];rh+=y[REMOTEHOST];
   for(int k=0;k<NF;k++){assert(y[k]>=0&&y[k]<256);out[s*NF+k]=static_cast<uint8_t>(y[k]);}
  }
  assert(del==produced&&del==ca&&del==cb&&del==ck&&del==cl&&del==cu&&ro==rh);
  assert(trans==ship+ro&&trans==original-budget&&budget>=0);
  if(t>=ON&&t<END)shock_del+=del;
  raw.write(reinterpret_cast<char*>(out.data()),out.size());
 }
 assert(shock_del<=bound[1]);if(bound[2])assert(shock_del<48*(END-ON));
}
int main(){
 ifstream f("worlds.bin",ios::binary);vector<uint8_t> in(NS*NG*NA*NT*NR*6);f.read(reinterpret_cast<char*>(in.data()),in.size());assert((size_t)f.gcount()==in.size());
 ofstream raw("raw.bin",ios::binary),bounds("bounds.bin",ios::binary);
 for(int w=0;w<NS;w++){
  for(int g=0;g<NG;g++)for(int a=0;a<NA;a++)for(int e=0;e<NE;e++){
   auto b=diagnostic(in,w,g,a,e);array<uint16_t,3> bs={uint16_t(b[0]),uint16_t(b[1]),uint16_t(b[2])};bounds.write(reinterpret_cast<char*>(bs.data()),sizeof(bs));
   for(int p=0;p<NP;p++)simulate(in,w,g,a,e,p,raw,b);
  }
  cout<<"World "<<8301+w<<" passed"<<endl;
 }
 cout<<"PASS "<<NS*NG*NA*NE*NP<<" trajectories; "<<NS*NG*NA*NE*NP*NT<<" periods; exact integer balances, bounds, transport, FIFO, caps"<<endl;
}
