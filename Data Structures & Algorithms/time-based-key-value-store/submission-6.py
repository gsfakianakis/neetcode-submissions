class TimeMap:

    def __init__(self):
        self.keystore = {}

    def _serach_timestamp(self, key:str, target_ts: int) -> int:
        if key not in self.keystore:
            return -1 
        values = self.keystore[key]

        l,r = 0, len(values) - 1
        res = -1

        while l<=r:
            m = l + (r-l)//2
            if target_ts == values[m][1]:
                return m
            
            if values[m][1] < target_ts:
                res = m
                l = m + 1
            else:
                r = m-1
        
        return res

        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.keystore:
            self.keystore[key] = []

        self.keystore[key].append([value, timestamp])
        

    def get(self, key: str, timestamp: int) -> str:
        active_index_at_timestamp = self._serach_timestamp(key, timestamp)

        if active_index_at_timestamp >= 0:
            return self.keystore[key][active_index_at_timestamp][0]
        else:
            return ""

        
