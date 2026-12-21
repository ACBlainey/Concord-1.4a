"""V062: standalone board and recipient-addressed peer mechanisms."""
from addressed import AddressedWorld,CoveragePeriodic
from dependency061 import CLASSES as PREVIOUS,HEALTHY,label
POLICIES=("board","peer","none","board_outage","peer_outage")
START=81; END=160
class NoCommunication(CoveragePeriodic):
    def _send(self,a,observed):
        return
class PeerOutage(AddressedWorld):
    def _send(self,a,observed):
        if START-1<=self.tick<=END:return
        return super()._send(a,observed)
CLASSES={"board":PREVIOUS[HEALTHY],"peer":AddressedWorld,"none":NoCommunication,
         "board_outage":PREVIOUS[label(80,"lost")],"peer_outage":PeerOutage}
