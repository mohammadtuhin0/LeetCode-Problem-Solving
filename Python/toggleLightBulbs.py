class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        
        on = []
        for bulb in bulbs:
            if bulb in on:
                on.remove(bulb)
            else:
                on.append(bulb)
                
        return sorted(on)
        
bulbs = [10, 30, 20, 10]
obj = Solution()
print(obj.toggleLightBulbs(bulbs))