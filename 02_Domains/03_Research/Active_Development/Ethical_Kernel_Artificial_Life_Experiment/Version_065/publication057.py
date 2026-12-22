"""V057 local publication: V056 retrieval trigger factored out, unchanged reply semantics."""
from addressed import ScheduledWorld,CoverageMixin
from conditional import reason

class PublicationWorld(ScheduledWorld):
    poll_phase=0
    retirement=1
    poll_period=5
    sector_size=7
    board_cap=8
    COUNTERS=("publication_attempts","publication_updated","publication_no_update","board_region_writes","board_opportunity_writes",
              "board_evictions","board_expirations","board_capacity_rejections","query_attempts","query_empty","query_replies",
              "reply_regions","reply_opportunities","reply_late","reply_preentry","reply_absent_author","reply_age_sum",
              "membership_entries","membership_changes","member_entry_replies","board_record_ticks")
    def __init__(self,config,seed):
        assert config.message_period in (3,5,10) and config.message_cost==0 and config.report_distortion=="none"
        self.boards={}
        self.pending=[]
        self.board_replacements=0
        self.memberships={}
        self.sectors_ever=set()
        self.board_counts=dict.fromkeys(self.COUNTERS,0)
        self.max_total_board_records=self.max_sector_board_records=0
        super().__init__(config,seed)

    def _sector(self,a):
        return (a.x//self.sector_size,a.y//self.sector_size)

    def _die(self,a,starvation):
        self.memberships.pop(a.id,None)
        super()._die(a,starvation)

    @staticmethod
    def _topic(payload,kind):return payload[1] if kind==0 else payload[0]
    @staticmethod
    def _obs(payload,kind):return payload[3] if kind==0 else payload[4]
    @staticmethod
    def _author(payload,kind):return payload[5] if kind==0 else payload[6]
    @staticmethod
    def _rank(payload,kind):return (payload[3],payload[4],-payload[5]) if kind==0 else (payload[4],-payload[6])

    def _valid(self,rec,kind,now):
        p,t=rec
        if not 1<=now-t<=self.retirement:return False
        if kind==0:return now-p[3]<=20
        return p[5]>now and p[3]>0

    def _prune(self,now):
        for sector,(regions,sites) in list(self.boards.items()):
            for kind,table in enumerate((regions,sites)):
                for key,rec in list(table.items()):
                    if not self._valid(rec,kind,now):
                        del table[key];self.board_counts["board_expirations"]+=1
            if not regions and not sites:del self.boards[sector]

    def _publish_commit(self):
        b=self.board_counts
        for sector,region,opp,tick in self.pending:
            tables=self.boards.setdefault(sector,({},{}));changed=False
            for kind,p in enumerate((region,opp)):
                if p is None:continue
                rec=(p,tick)
                if not self._valid(rec,kind,tick+1):continue
                table=tables[kind];key=self._topic(p,kind);old=table.get(key)
                if old is not None and self._rank(p,kind)<=self._rank(old[0],kind):continue
                table[key]=rec
                if len(table)>self.board_cap:
                    victim=min(table,key=lambda k:(self._obs(table[k][0],kind),k))
                    del table[victim]
                    if victim==key:
                        b["board_capacity_rejections"]+=1;continue
                    b["board_evictions"]+=1
                self.board_replacements+=int(old is not None)
                b["board_region_writes" if kind==0 else "board_opportunity_writes"]+=1
                changed=True
            b["publication_updated" if changed else "publication_no_update"]+=1
            if not any(tables):self.boards.pop(sector)
        self.pending.clear()

    def _send(self,a,observed):
        c=self.c;g=self.gate
        if (self.tick+a.id)%c.message_period:return
        g["slots"]+=1
        if a.energy<=c.metabolism:
            g["energy_blocked"]+=1;return
        estimates=self._estimates(a)
        top=max(estimates.items(),key=lambda kv:(kv[1][0],kv[1][1],-kv[0])) if estimates else None
        visible=[r for r in self._opportunity_observations(a) if r[3]>0] if c.opportunity_ecology!="none" else []
        opp=max(visible,key=lambda r:(r[3],-r[0])) if visible else None
        if top is None and opp is None:
            g["no_payload"]+=1;return
        sector=self._sector(a);self.sectors_ever.add(sector)
        regions,sites=self.sent_ledger.setdefault(a.id,({},{}))
        rk=(sector,top[0]) if top else None;ok=(sector,opp[0]) if opp else None
        ot=reason(sites,ok,opp[3],opp[4],self.tick,8,5) if opp else None
        rt=reason(regions,rk,top[1][0],top[1][1],self.tick,1,10) if top else None
        trigger=("opportunity_"+ot if ot else "region_"+rt if rt else None)
        if trigger is None:
            g["no_change"]+=1;return
        g["triggered"]+=1;g[trigger]+=1;g["attempted"]+=1;g["admitted"]+=1
        self.board_counts["publication_attempts"]+=1
        region=None
        if top:
            r,(food,tick,count,source)=top
            region=("region",r,food,tick,count,source)
            self._remember_admission(regions,rk,food,tick)
        if opp:self._remember_admission(sites,ok,opp[3],opp[4])
        self.max_region_ledger=max(self.max_region_ledger,len(regions))
        self.max_opportunity_ledger=max(self.max_opportunity_ledger,len(sites))
        self.pending.append((sector,region,opp,self.tick))

    def _query(self,a,sector):
        # Explicit local retained-version exclusions; service inspects only provided version summary.
        regions,sites=self.boards.get(sector,({},{}))
        rq={key:(r[1],r[2],-r[3]) for key,r in a.region_reports.items() if self.tick-r[1]<=20}
        oq={key:r[4] for key,r in a.opportunity_memory.items() if r[5]>self.tick}
        mine=a.id
        r=[rec for key,rec in regions.items() if self._valid(rec,0,self.tick) and rec[0][5]!=mine and self._rank(rec[0],0)>rq.get(key,(-1,-1,-1))]
        o=[rec for key,rec in sites.items() if self._valid(rec,1,self.tick) and rec[0][6]!=mine and rec[0][4]>oq.get(key,-1)]
        return (max(r,key=lambda rec:(rec[0][2],rec[0][3],-rec[0][1])) if r else None,
                max(o,key=lambda rec:(rec[0][3],-rec[0][0])) if o else None)

    def _should_poll(self,a,entered):
        return (self.tick+a.id-self.poll_phase)%self.poll_period==0

    def _receive(self,a):
        b=self.board_counts
        sector=self._sector(a);self.sectors_ever.add(sector)
        prior=self.memberships.get(a.id);entered=prior is None or prior[0]!=sector
        if entered:
            self.memberships[a.id]=(sector,self.tick);b["membership_entries"]+=1
            b["membership_changes"]+=int(prior is not None)
        if self._should_poll(a,entered):
            b["query_attempts"]+=1
            rr,oo=self._query(a,sector)
            if rr or oo:
                b["query_replies"]+=1;b["reply_regions"]+=bool(rr);b["reply_opportunities"]+=bool(oo)
                recs=[(kind,rec) for kind,rec in enumerate((rr,oo)) if rec is not None]
                b["reply_late"]+=int(any(self.tick-t>1 for _,(_,t) in recs))
                b["reply_preentry"]+=int(any(t<self.memberships[a.id][1] for _,(_,t) in recs))
                b["reply_absent_author"]+=int(any(self._author(p,kind) not in self.agents for kind,(p,t) in recs))
                b["reply_age_sum"]+=max(self.tick-t for _,(_,t) in recs)
                b["member_entry_replies"]+=int(entered)
                # A local-service reply is one copy. Reader initiated it; virtual link length 1.
                due=(a.messages_sent+1)%self.c.message_cost_interval==0
                self.message_billing_events+=int(due)
                self.messages_sent+=1;a.messages_sent+=1;self.send_distance_sum+=1
                assert not a.inbox and not a.opportunity_inbox
                report=self._distort(rr[0]) if rr else None
                a.inbox.append((self.tick,report))
                self.region_reports_sent+=bool(rr)
                if oo:
                    a.opportunity_inbox.append((self.tick,oo[0]));self.opportunity_reports_sent+=1
            else:b["query_empty"]+=1
        super()._receive(a)

    def step(self):
        self._prune(self.tick+1)
        super().step()
        self._publish_commit()
        n=sum(len(r)+len(o) for r,o in self.boards.values())
        self.board_counts["board_record_ticks"]+=n
        self.max_total_board_records=max(self.max_total_board_records,n)
        self.max_sector_board_records=max(self.max_sector_board_records,max((len(r)+len(o) for r,o in self.boards.values()),default=0))

    def check(self):
        CoverageMixin.check(self)
        b=self.board_counts;g=self.gate
        assert not self.pending
        assert g["slots"]==sum(g[k] for k in ("energy_blocked","no_payload","no_recipient","no_change","triggered"))
        assert g["triggered"]==g["attempted"]==g["admitted"]==b["publication_attempts"]==sum(g[k] for k in self.REASONS)
        assert b["publication_updated"]+b["publication_no_update"]==b["publication_attempts"]
        assert b["query_attempts"]==b["query_empty"]+b["query_replies"]
        assert b["query_replies"]==self.messages_sent==self.messages_received and self.messages_dropped==0
        assert b["reply_regions"]==self.region_reports_sent==self.region_reports_received
        assert b["reply_opportunities"]==self.opportunity_reports_sent==self.opportunity_reports_received
        assert all(b[k]<=b["query_replies"] for k in ("reply_late","reply_preentry","reply_absent_author","member_entry_replies"))
        assert b["reply_age_sum"]<=self.retirement*b["query_replies"]
        if self.retirement==1:assert b["reply_late"]==0
        n=sum(len(r)+len(o) for r,o in self.boards.values())
        assert n==b["board_region_writes"]+b["board_opportunity_writes"]-b["board_evictions"]-b["board_expirations"]-self.board_replacements
        assert all(len(r)<=self.board_cap and len(o)<=self.board_cap for r,o in self.boards.values())
        assert self.max_sector_board_records<=2*self.board_cap
        assert self.max_total_board_records<=2*self.board_cap*((self.c.width+self.sector_size-1)//self.sector_size)*((self.c.height+self.sector_size-1)//self.sector_size)
        assert self.max_region_ledger<=8 and self.max_opportunity_ledger<=8
        assert self.sent_ledger.keys()<=self.agents.keys()
        assert self.memberships.keys()<=self.agents.keys()

    def stats(self):
        return dict(super().stats(),**self.board_counts,board_current_records=sum(len(r)+len(o) for r,o in self.boards.values()),
                    board_replacements=self.board_replacements,max_total_board_records=self.max_total_board_records,
                    max_sector_board_records=self.max_sector_board_records,sectors_ever=len(self.sectors_ever))

class Transient5(PublicationWorld):pass
class Persistent5(PublicationWorld):retirement=20
class Transient10(PublicationWorld):poll_period=10
class Persistent10(PublicationWorld):retirement=20;poll_period=10
