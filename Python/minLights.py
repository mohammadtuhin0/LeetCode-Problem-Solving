class Solution(object):
    def minLights(self, lights):
        """
        :type lights: List[int]
        :rtype: int
        """
        n = len(lights)
        
        diff = [0] * (n + 1)
        
        
        for i in range(n):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i])
                
                diff[left] += 1
                diff[right + 1] -= 1
                
        ans = 0
        active = 0
        covered = -1
        
        for i in range(n):
            active += diff[i]
            
            if active > 0:
                covered = max(covered, i)
                
            if i > covered:
                ans += 1
                covered = min(n - 1, i + 2)
                
        return ans
    
lights = [0, 0, 0, 0]
obj = Solution()
print(obj.minLights(lights))