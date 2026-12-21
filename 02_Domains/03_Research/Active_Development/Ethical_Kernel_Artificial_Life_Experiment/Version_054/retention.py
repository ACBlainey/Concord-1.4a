"""V054: vary only publication retention; unchanged five-tick cadence."""
from publication import PublicationWorld
class Retention3(PublicationWorld):
    retirement = 3
class Retention5(PublicationWorld):
    retirement = 5
class Retention10(PublicationWorld):
    retirement = 10
