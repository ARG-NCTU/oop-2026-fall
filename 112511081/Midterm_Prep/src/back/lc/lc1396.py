class UndergroundSystem:
    def __init__(self):
        self.ins = {}
        self.trips = {}
    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.ins[id] = (stationName, t)
    def checkOut(self, id: int, stationName: str, t: int) -> None:
        s, t0 = self.ins.pop(id)
        tot, cnt = self.trips.get((s, stationName), (0, 0))
        self.trips[(s, stationName)] = (tot + t - t0, cnt + 1)
    def getAverageTime(self, startStation: str, endStation: str) -> float:
        tot, cnt = self.trips[(startStation, endStation)]
        return tot / cnt
