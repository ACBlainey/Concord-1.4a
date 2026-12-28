// V012 derives matched V011 with standby state, age, paid tests, restart and headroom.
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
constexpr int NS=48, NG=2, NA=4, NT=120, NR=4, NE=6, NP=11, NF=58;
constexpr array<int,3> AMPS={0,2,3};
// kind: 0 single, 1 active, 2 warm, 3 cold. head=0 fixed, >0 flex.
struct Policy{int target,lead;bool pre;int kind,head,interval;bool early;};
constexpr array<Policy,11> POL={Policy{24,10,false,0,0,0,false},{24,10,false,1,0,0,false},{24,10,false,2,0,0,false},{24,10,false,3,0,10,false},{24,10,false,1,1,0,false},{24,10,false,2,1,0,false},{24,10,false,3,1,0,false},{24,10,false,3,1,10,false},{24,10,false,3,1,5,false},{24,10,false,3,1,10,true},{24,10,false,3,3,10,false}};
constexpr int ON=40, END=80, CAP=36, INIT=12;
struct Store{
 deque<pair<int,int>> lots;
 int qty=0;
 Store(int life){lots.push_back({life,INIT});qty=INIT;}
 int expire(int t){int q=0;while(!lots.empty()&&lots.front().first<=t){q+=lots.front().second;lots.pop_front();}qty-=q;return q;}
 int add(int n,int expiry){int q=min(n,CAP-qty);if(q){lots.push_back({expiry,q});qty+=q;}return q;}
 void receive(int n,int expiry){
  assert(n>=0&&qty+n<=CAP);if(!n)return;
  auto it=lots.begin();while(it!=lots.end()&&it->first<expiry)++it;
  if(it!=lots.end()&&it->first==expiry)it->second+=n;else lots.insert(it,{expiry,n});
  qty+=n;
 }
 int eligible(int t)const{int v=0;for(auto p:lots)if(p.first>t+1)v+=p.second;return v;}
 void send(int n,int t,Store& recipient){
  assert(n>=0&&n<=eligible(t)&&recipient.qty+n<=CAP);qty-=n;
  auto it=lots.begin();while(n){assert(it!=lots.end());if(it->first<=t+1){++it;continue;}
   int take=min(n,it->second);recipient.receive(take,it->first);n-=take;it->second-=take;
   if(it->second==0)it=lots.erase(it);else ++it;
  }
 }
 void use(int n){assert(n>=0&&n<=qty);qty-=n;while(n){assert(!lots.empty());auto &p=lots.front();int q=min(n,p.second);p.second-=q;n-=q;if(!p.second)lots.pop_front();}}
};
enum {D,A,B,SA,SB,XA,XB,OA,OB,IA,IB,EA,EB,CA,CB,K,L,U,CK,CL,CU,DEL,HOST,MA,MB,ML,REMOTE,REMOTEHOST,TRANSPORT,ROOM,RECOVER,FRESH,AGEDOUT,AGEDIN,RESMOVE,DISCARD_B,AGE1,AGE2,AGE3,AGE4,AGE5,AGE6,AGE7,AGE8,GROSS_P,GROSS_Q,LOSS_P,LOSS_Q,MAINT,IDLE,HEAD,START,TEST,AGE,MODE,REMAIN,STARTED,TESTED};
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
struct Production{array<int,6>x;array<int,14>sup;};
using Supply= array<array<Production,NR>,NT>;
Supply prepare(const vector<uint8_t>& in,int w,int g,int a,int e,int p){
 Supply out{};const auto pol=POL[p];
 for(int site=0;site<NR;site++){
  int age=0,remaining=0;bool prev=false,started=false;
  for(int t=0;t<NT;t++){
   auto &y=out[t][site];for(int k=0;k<6;k++)y.x[k]=in[inputidx(w,g,a,t,site,k)];
   const int gross=y.x[2],qcap=pol.kind?gross/2:0;
   const bool event=t>=ON&&t<(e==5?ON+4:END),plost=event&&(e==1||e==3||e==4||e==5),qlost=event&&(e==2||e==3);
   const bool request=pol.kind>=2&&(pol.early?(t>=30&&t<END):plost);
   if(request&&!prev){remaining=pol.kind==2?2:2+min(10,age/4);started=false;}
   if(!request){remaining=0;started=false;}
   const bool full=pol.kind==1||(request&&remaining==0&&!qlost);
   const bool begin=pol.kind>=2&&full&&request&&!started;
   if(begin)started=true;
   int qplan=full?qcap:(pol.kind==2?qcap/2:0);
   if(pol.head&&qlost)qplan=0;
   const int primary=pol.head?gross-qplan:gross-qcap;
   const int idle=gross-primary-qplan,lp=plost?primary:0,lq=qlost?qplan:0;
   int live=primary+qplan-lp-lq;
   const int charge=pol.kind==0?0:(full||request?1:(pol.kind==2&&t%2==0?1:0));
   const int maint=min(live,charge);live-=maint;
   const int head=min(live,pol.head);live-=head;
   const int startup=begin?min(live,2):0;live-=startup;
   const bool exercise=pol.kind==3&&!request&&!qlost&&pol.interval>0&&t%pol.interval==0&&live>=2;
   const int test=exercise?2:0;live-=test;
   if(pol.kind==0)age=0;else if((full&&!qlost&&qplan>0)||exercise)age=0;else age++;
   int mode=pol.kind==0?5:(full?0:(pol.kind==2?(request?3:1):(request?4:2)));
   if(request&&remaining>0&&!qlost)remaining--;
   y.x[2]=live;y.sup={primary,qplan,lp,lq,maint,idle,head,startup,test,age,mode,remaining,int(begin),int(exercise)};
   assert(primary+qplan+idle==gross&&idle>=0&&lp<=primary&&lq<=qplan&&live>=0);
   assert(live+lp+lq+maint+idle+head+startup+test==gross);
   assert(!begin||(!qlost&&request&&full));assert(!exercise||test==2);
   prev=request;
  }
 }
 return out;
}
array<int,3> diagnostic(const Supply& supply){
 int stocksA=NR*CAP,stocksB=NR*CAP,aa=stocksA,bb=stocksB,flow=0,served=0;
 for(int t=ON;t<END;t++){
  array<int,6> sums{};
  for(int s=0;s<NR;s++){const auto &x=supply[t][s].x;for(int j=0;j<6;j++)sums[j]+=x[j];}
  stocksA+=sums[1];stocksB+=sums[2];aa+=sums[1];bb+=sums[2];int f=min({sums[0],sums[3],sums[4],sums[5]});flow+=f;
  int delivered=min({stocksA,stocksB,f});served+=delivered;stocksA-=delivered;stocksB-=delivered;
 }
 return {served,min({48*(END-ON),aa,bb,flow}),int(served<48*(END-ON))};
}
void simulate(const Supply& supply,int e,int p,ofstream& raw,array<int,3> bound){
 array<Store,NR> ar={Store(20),Store(20),Store(20),Store(20)},br={Store(8),Store(8),Store(8),Store(8)};
 int shock_del=0;
 for(int t=0;t<NT;t++){
  array<array<int,NF>,NR> r{};
  array<int,NR> as{},bs{},ks{},ls{},us{},need{};
  int budget=(e==4&&t>=ON&&t<END)?6:24, original=budget;
  for(int s=0;s<NR;s++){
   const auto &x=supply[t][s].x;const auto &sup=supply[t][s].sup;
   auto &y=r[s];for(int j=0;j<14;j++)y[GROSS_P+j]=sup[j];y[D]=x[0];need[s]=x[0];y[A]=x[1];y[B]=x[2];
   y[IA]=ar[s].qty;y[IB]=br[s].qty;
   y[XA]=ar[s].expire(t);y[XB]=br[s].expire(t);
   y[SA]=ar[s].add(x[1],t+20);y[SB]=br[s].add(x[2],t+8);
   y[OA]=x[1]-y[SA];y[OB]=x[2]-y[SB];
   as[s]=ar[s].qty;bs[s]=br[s].qty;ks[s]=y[K]=x[3];ls[s]=y[L]=x[4];us[s]=y[U]=x[5];
  }
  // Capture fresh overflow or move existing aged stock; no expiry reset.
  array<int,NR> leftOverflow{};for(int s=0;s<NR;s++)leftOverflow[s]=r[s][OB];
  auto reserve=[&](){
   const int target=POL[p].target;bool progress=true;
   while(progress&&budget>0){
    progress=false;
    for(int j=0;j<NR;j++){
     int dest=(t+j)%NR;int gap=target-br[dest].qty;if(gap<=0)continue;
     int src=-1;
     if(leftOverflow[dest]>0)src=dest;
     else for(int d=0;d<NR;d++)if(leftOverflow[d]>0&&(src<0||leftOverflow[d]>leftOverflow[src]))src=d;
     int n=0;
     if(src>=0){
      n=min({gap,4,budget,leftOverflow[src]});if(n<=0)continue;
      leftOverflow[src]-=n;br[dest].receive(n,t+8);r[src][RECOVER]+=n;r[dest][FRESH]+=n;
     }else{
      int maxsurplus=0;
      for(int d=0;d<NR;d++)if(d!=dest){
       int surplus=min(max(0,br[d].qty-target),br[d].eligible(t));
       if(surplus>maxsurplus){maxsurplus=surplus;src=d;}
      }
      if(src<0)continue;n=min({gap,4,budget,maxsurplus});if(n<=0)continue;
      br[src].send(n,t,br[dest]);r[src][AGEDOUT]+=n;r[dest][AGEDIN]+=n;bs[src]=br[src].qty;
     }
     bs[dest]=br[dest].qty;r[dest][RESMOVE]+=n;budget-=n;progress=true;
    }
   }
  };
  bool active=POL[p].target>0&&t>=ON-POL[p].lead&&t<ON;
  if(active&&POL[p].pre)reserve();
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
  {
   bool moved=true;
   while(moved&&budget>0){
    moved=false;
    for(int j=0;j<NR;j++){
     int origin=(t+j)%NR;if(!need[origin])continue;Route best;
     for(int h=0;h<NR;h++){
      if(ks[h]<=0||us[h]<=0)continue;
      int aa=donor(h,as,true),bb=donor(h,bs,true),ll=donor(h,ls,true);
      if(aa<0||bb<0||ll<0)continue;
      int cost=int(origin!=h)+int(aa!=h)+int(bb!=h)+int(ll!=h);
      int n=min({4,need[origin],as[aa],bs[bb],ks[h],ls[ll],us[h],cost?budget/cost:1000});
      if(n<=0)continue;Route q={h,aa,bb,ll,cost,n};if(best.h<0||better(q,best))best=q;
     }
     if(best.h>=0){perform(origin,best);moved=true;}
    }
   }
  }
  if(active&&!POL[p].pre)reserve();
  int del=0, produced=0, ca=0,cb=0,ck=0,cl=0,cu=0,trans=0,ship=0,ro=0,rh=0,res=0,recovered=0,fresh=0,agedout=0,agedin=0;
  array<uint8_t,NR*NF> out{};
  for(int s=0;s<NR;s++){
   auto &y=r[s];y[EA]=as[s];y[EB]=bs[s];y[ROOM]=original;
   assert(ar[s].qty==as[s]&&br[s].qty==bs[s]);
   y[DISCARD_B]=leftOverflow[s];
   assert(y[RECOVER]+y[DISCARD_B]==y[OB]);
   assert(y[IA]+y[A]==y[XA]+y[OA]+y[CA]+y[EA]);
   assert(y[IB]-y[XB]+y[SB]+y[FRESH]+y[AGEDIN]-y[AGEDOUT]-y[CB]==y[EB]);
   int ages=0;for(auto z:br[s].lots){assert(z.first>t&&z.first<=t+8);y[AGE1+z.first-t-1]+=z.second;ages+=z.second;}
   assert(ages==y[EB]);
   if(!active){assert(y[RECOVER]==0&&y[FRESH]==0&&y[AGEDIN]==0&&y[AGEDOUT]==0&&y[RESMOVE]==0);}
   recovered+=y[RECOVER];fresh+=y[FRESH];agedout+=y[AGEDOUT];agedin+=y[AGEDIN];res+=y[RESMOVE];
   assert(y[SA]+y[OA]==y[A]&&y[SB]+y[OB]==y[B]);
   assert(y[EA]>=0&&y[EA]<=CAP&&y[EB]>=0&&y[EB]<=CAP);
   assert(y[CK]<=y[K]&&y[CL]<=y[L]&&y[CU]<=y[U]&&y[DEL]<=y[D]);assert(y[CK]==y[HOST]&&y[CU]==y[HOST]);
   del+=y[DEL];produced+=y[HOST];ca+=y[CA];cb+=y[CB];ck+=y[CK];cl+=y[CL];cu+=y[CU];
   trans+=y[TRANSPORT];ship+=y[MA]+y[MB]+y[ML];ro+=y[REMOTE];rh+=y[REMOTEHOST];
   for(int k=0;k<NF;k++){assert(y[k]>=0&&y[k]<256);out[s*NF+k]=static_cast<uint8_t>(y[k]);}
  }
  assert(del==produced&&del==ca&&del==cb&&del==ck&&del==cl&&del==cu&&ro==rh);
  assert(trans==ship+ro&&trans+res==original-budget&&budget>=0);
  assert(recovered==fresh&&agedout==agedin&&res==fresh+agedin);
  if(t>=ON&&t<END)shock_del+=del;
  raw.write(reinterpret_cast<char*>(out.data()),out.size());
 }
 assert(shock_del<=bound[1]);if(bound[2])assert(shock_del<48*(END-ON));
}
int main(){
 ifstream f("worlds.bin",ios::binary);vector<uint8_t> in(NS*NG*NA*NT*NR*6);f.read(reinterpret_cast<char*>(in.data()),in.size());assert((size_t)f.gcount()==in.size());
 ofstream raw("raw012.bin",ios::binary),bounds("bounds012.bin",ios::binary);
 for(int w=0;w<NS;w++){
  for(int g=0;g<NG;g++)for(int a:AMPS)for(int e=0;e<NE;e++)for(int p=0;p<NP;p++){
   auto supply=prepare(in,w,g,a,e,p);auto b=diagnostic(supply);array<uint16_t,3> bs={uint16_t(b[0]),uint16_t(b[1]),uint16_t(b[2])};bounds.write(reinterpret_cast<char*>(bs.data()),sizeof(bs));
   simulate(supply,e,p,raw,b);
  }
  cout<<"World "<<8301+w<<" passed"<<endl;
 }
 cout<<"PASS "<<NS*NG*AMPS.size()*NE*NP<<" trajectories; "<<NS*NG*AMPS.size()*NE*NP*NT<<" periods; exact integer balances, bounds, transport, FIFO, caps"<<endl;
}
