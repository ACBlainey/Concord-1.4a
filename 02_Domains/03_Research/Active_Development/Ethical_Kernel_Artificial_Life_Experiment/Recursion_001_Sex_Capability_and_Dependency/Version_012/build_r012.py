"""Extend the byte-identical V011 kernel only at B production and raw ledger."""
from pathlib import Path
root=Path(__file__).resolve().parent
s=(root/'model_r011.cpp').read_text()
def replace(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
replace('NE=5, NP=8, NF=49;', 'NE=6, NP=11, NF=58;')
replace('struct Policy{int target,lead;bool pre;int frac,cost;};\nconstexpr array<Policy,8> POL={Policy{0,0,false,0,0},{24,10,false,0,0},{24,10,false,1,0},{24,10,false,1,1},{24,10,false,1,3},{24,10,false,2,0},{24,10,false,2,1},{24,10,false,2,3}};', '''// kind: 0 single, 1 active, 2 warm, 3 cold. head=0 fixed, >0 flex.
struct Policy{int target,lead;bool pre;int kind,head,interval;bool early;};
constexpr array<Policy,11> POL={Policy{24,10,false,0,0,0,false},{24,10,false,1,0,0,false},{24,10,false,2,0,0,false},{24,10,false,3,0,10,false},{24,10,false,1,1,0,false},{24,10,false,2,1,0,false},{24,10,false,3,1,0,false},{24,10,false,3,1,10,false},{24,10,false,3,1,5,false},{24,10,false,3,1,10,true},{24,10,false,3,3,10,false}};''')
replace('LOSS_P,LOSS_Q,MAINT};','LOSS_P,LOSS_Q,MAINT,IDLE,HEAD,START,TEST,AGE,MODE,REMAIN,STARTED,TESTED};')
start=s.index('void scenario_inputs(');end=s.index('array<int,3> diagnostic(',start)
s=s[:start]+'''struct Production{array<int,6>x;array<int,14>sup;};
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
'''+s[end:]
replace('array<int,3> diagnostic(const vector<uint8_t>& in,int w,int g,int a,int e,int p){','array<int,3> diagnostic(const Supply& supply){')
replace('array<int,6>x;array<int,5>sup;scenario_inputs(in,w,g,a,e,p,t,s,x,sup);for(int j=0;j<6;j++)sums[j]+=x[j];','const auto &x=supply[t][s].x;for(int j=0;j<6;j++)sums[j]+=x[j];')
replace('void simulate(const vector<uint8_t>& in,int w,int g,int a,int e,int p,ofstream& raw,array<int,3> bound){','void simulate(const Supply& supply,int e,int p,ofstream& raw,array<int,3> bound){')
replace('array<int,6> x;array<int,5>sup;scenario_inputs(in,w,g,a,e,p,t,s,x,sup);\n   auto &y=r[s];for(int j=0;j<5;j++)y[GROSS_P+j]=sup[j];','const auto &x=supply[t][s].x;const auto &sup=supply[t][s].sup;\n   auto &y=r[s];for(int j=0;j<14;j++)y[GROSS_P+j]=sup[j];')
replace('ofstream raw("raw011.bin",ios::binary),bounds("bounds011.bin",ios::binary);','ofstream raw("raw012.bin",ios::binary),bounds("bounds012.bin",ios::binary);')
replace('auto b=diagnostic(in,w,g,a,e,p);','auto supply=prepare(in,w,g,a,e,p);auto b=diagnostic(supply);')
replace('simulate(in,w,g,a,e,p,raw,b);','simulate(supply,e,p,raw,b);')
replace('// V011 generated from V010 with budget-conserving split production, overhead and failure modes.','// V012 derives matched V011 with standby state, age, paid tests, restart and headroom.')
replace('bool active=p>0&&t>=ON-POL[p].lead&&t<ON;', 'bool active=POL[p].target>0&&t>=ON-POL[p].lead&&t<ON;')
(root/'model_r012.cpp').write_text(s)
