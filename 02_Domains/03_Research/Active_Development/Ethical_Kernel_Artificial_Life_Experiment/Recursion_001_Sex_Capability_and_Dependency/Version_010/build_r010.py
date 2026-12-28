"""Generate V010 standalone kernel from byte-identical archived V009 source.
Every replacement is checked; preserve V009 source separately."""
from pathlib import Path
root=Path(__file__).resolve().parent
s=(root/'model_r009.cpp').read_text()
def replace(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
replace('constexpr int NS=48, NG=2, NA=4, NT=120, NR=4, NE=6, NP=4, NF=30;', '''constexpr int NS=48, NG=2, NA=4, NT=120, NR=4, NE=3, NP=10, NF=44;
constexpr array<int,3> AMPS={0,2,3};
struct Policy{int target,lead;bool pre;};
constexpr array<Policy,10> POL={Policy{0,0,false},{12,2,false},{12,10,false},{24,2,false},{24,10,false},{36,2,false},{36,10,false},{36,2,true},{36,10,true},{36,30,false}};''')
replace(' void use(int n){', ''' void receive(int n,int expiry){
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
 void use(int n){''')
replace('TRANSPORT,ROOM};','TRANSPORT,ROOM,RECOVER,FRESH,AGEDOUT,AGEDIN,RESMOVE,DISCARD_B,AGE1,AGE2,AGE3,AGE4,AGE5,AGE6,AGE7,AGE8};')
replace('if(e==1)x[2]=0; else if(e==2)x[3]/=2; else if(e==3)x[4]/=2; else if(e==4)x[5]/=2;','if(e==1||e==2)x[2]=0;')
replace('int budget=(e==5&&t>=ON&&t<END)?6:24, original=budget;', 'int budget=(e==2&&t>=ON&&t<END)?6:24, original=budget;')
replace('  auto perform=[&](int origin,const Route &q){','''  // Capture fresh overflow or move existing aged stock; no expiry reset.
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
  bool active=p>0&&t>=ON-POL[p].lead&&t<ON;
  if(active&&POL[p].pre)reserve();
  auto perform=[&](int origin,const Route &q){''')
replace('  if(p>0){\n   bool moved=true;', '  {\n   bool moved=true;')
replace('      if(p==1&&h!=origin)continue;\n','')
replace('ll=donor(h,ls,p>=3)','ll=donor(h,ls,true)')
replace('  int del=0, produced=0, ca=0,cb=0,ck=0,cl=0,cu=0,trans=0,ship=0,ro=0,rh=0;', '''  if(active&&!POL[p].pre)reserve();
  int del=0, produced=0, ca=0,cb=0,ck=0,cl=0,cu=0,trans=0,ship=0,ro=0,rh=0,res=0,recovered=0,fresh=0,agedout=0,agedin=0;''')
replace('   assert(y[IA]+y[A]==y[XA]+y[OA]+y[CA]+y[EA]);assert(y[IB]+y[B]==y[XB]+y[OB]+y[CB]+y[EB]);','''   y[DISCARD_B]=leftOverflow[s];
   assert(y[RECOVER]+y[DISCARD_B]==y[OB]);
   assert(y[IA]+y[A]==y[XA]+y[OA]+y[CA]+y[EA]);
   assert(y[IB]-y[XB]+y[SB]+y[FRESH]+y[AGEDIN]-y[AGEDOUT]-y[CB]==y[EB]);
   int ages=0;for(auto z:br[s].lots){assert(z.first>t&&z.first<=t+8);y[AGE1+z.first-t-1]+=z.second;ages+=z.second;}
   assert(ages==y[EB]);
   if(!active){assert(y[RECOVER]==0&&y[FRESH]==0&&y[AGEDIN]==0&&y[AGEDOUT]==0&&y[RESMOVE]==0);}
   recovered+=y[RECOVER];fresh+=y[FRESH];agedout+=y[AGEDOUT];agedin+=y[AGEDIN];res+=y[RESMOVE];''')
replace('   if(p==0){assert(y[DEL]==y[HOST]&&y[HOST]==y[CA]&&y[HOST]==y[CB]&&y[HOST]==y[CL]&&y[TRANSPORT]==0);}\n   if(p<2)assert(y[REMOTE]==0);if(p<3)assert(y[ML]==0);\n','')
replace('  assert(trans==ship+ro&&trans==original-budget&&budget>=0);','  assert(trans==ship+ro&&trans+res==original-budget&&budget>=0);\n  assert(recovered==fresh&&agedout==agedin&&res==fresh+agedin);')
replace('ofstream raw("raw.bin",ios::binary),bounds("bounds.bin",ios::binary);','ofstream raw("raw010.bin",ios::binary),bounds("bounds010.bin",ios::binary);')
replace('for(int g=0;g<NG;g++)for(int a=0;a<NA;a++)for(int e=0;e<NE;e++){','for(int g=0;g<NG;g++)for(int a:AMPS)for(int e=0;e<NE;e++){')
replace('cout<<"PASS "<<NS*NG*NA*NE*NP<<" trajectories; "<<NS*NG*NA*NE*NP*NT','cout<<"PASS "<<NS*NG*AMPS.size()*NE*NP<<" trajectories; "<<NS*NG*AMPS.size()*NE*NP*NT')
(root/'model_r010.cpp').write_text('// V010 generated from V009 with reserve handling extension.\n'+s)
