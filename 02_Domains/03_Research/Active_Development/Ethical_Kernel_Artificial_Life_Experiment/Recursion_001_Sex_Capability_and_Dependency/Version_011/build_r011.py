"""Derive V011 from the unchanged V010 allocation kernel."""
from pathlib import Path
root=Path(__file__).resolve().parent
s=(root/'model_r010.cpp').read_text()
def replace(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
replace('NE=3, NP=10, NF=44;', 'NE=5, NP=8, NF=49;')
replace('struct Policy{int target,lead;bool pre;};\nconstexpr array<Policy,10> POL={Policy{0,0,false},{12,2,false},{12,10,false},{24,2,false},{24,10,false},{36,2,false},{36,10,false},{36,2,true},{36,10,true},{36,30,false}};', '''struct Policy{int target,lead;bool pre;int frac,cost;};
constexpr array<Policy,8> POL={Policy{0,0,false,0,0},{24,10,false,0,0},{24,10,false,1,0},{24,10,false,1,1},{24,10,false,1,3},{24,10,false,2,0},{24,10,false,2,1},{24,10,false,2,3}};''')
replace('AGE7,AGE8};','AGE7,AGE8,GROSS_P,GROSS_Q,LOSS_P,LOSS_Q,MAINT};')
replace('void scenario_inputs(const vector<uint8_t>& in,int w,int g,int a,int e,int t,int s,array<int,6>& x){\n for(int k=0;k<6;k++)x[k]=in[inputidx(w,g,a,t,s,k)];\n if(t>=ON&&t<END){\n  if(e==1||e==2)x[2]=0;\n }\n}', '''void scenario_inputs(const vector<uint8_t>& in,int w,int g,int a,int e,int p,int t,int s,array<int,6>& x,array<int,5>& supply){
 for(int k=0;k<6;k++)x[k]=in[inputidx(w,g,a,t,s,k)];
 const int gross=x[2],q=gross*POL[p].frac/4,primary=gross-q;
 const bool event=t>=ON&&t<END;
 const int lp=(event&&(e==1||e==3||e==4))?primary:0,lq=(event&&(e==2||e==3))?q:0;
 const int live=gross-lp-lq,maint=min(live,POL[p].cost);
 x[2]=live-maint;supply={primary,q,lp,lq,maint};
 assert(primary+q==gross&&lp<=primary&&lq<=q&&maint<=live);
 assert(x[2]>=0&&x[2]+lp+lq+maint==gross);
}''')
replace('int a,int e){\n int stocksA','int a,int e,int p){\n int stocksA')
replace('array<int,6>x;scenario_inputs(in,w,g,a,e,t,s,x);for(int j=0;j<6;j++)sums[j]+=x[j];','array<int,6>x;array<int,5>sup;scenario_inputs(in,w,g,a,e,p,t,s,x,sup);for(int j=0;j<6;j++)sums[j]+=x[j];')
replace('int budget=(e==2&&t>=ON&&t<END)?6:24, original=budget;', 'int budget=(e==4&&t>=ON&&t<END)?6:24, original=budget;')
replace('array<int,6> x;scenario_inputs(in,w,g,a,e,t,s,x);\n   auto &y=r[s];','array<int,6> x;array<int,5>sup;scenario_inputs(in,w,g,a,e,p,t,s,x,sup);\n   auto &y=r[s];for(int j=0;j<5;j++)y[GROSS_P+j]=sup[j];')
replace('ofstream raw("raw010.bin",ios::binary),bounds("bounds010.bin",ios::binary);','ofstream raw("raw011.bin",ios::binary),bounds("bounds011.bin",ios::binary);')
replace('''for(int g=0;g<NG;g++)for(int a:AMPS)for(int e=0;e<NE;e++){
   auto b=diagnostic(in,w,g,a,e);array<uint16_t,3> bs={uint16_t(b[0]),uint16_t(b[1]),uint16_t(b[2])};bounds.write(reinterpret_cast<char*>(bs.data()),sizeof(bs));
   for(int p=0;p<NP;p++)simulate(in,w,g,a,e,p,raw,b);
  }''','''for(int g=0;g<NG;g++)for(int a:AMPS)for(int e=0;e<NE;e++)for(int p=0;p<NP;p++){
   auto b=diagnostic(in,w,g,a,e,p);array<uint16_t,3> bs={uint16_t(b[0]),uint16_t(b[1]),uint16_t(b[2])};bounds.write(reinterpret_cast<char*>(bs.data()),sizeof(bs));
   simulate(in,w,g,a,e,p,raw,b);
  }''')
replace('// V010 generated from V009 with reserve handling extension.','// V011 generated from V010 with budget-conserving split production, overhead and failure modes.')
(root/'model_r011.cpp').write_text(s)
