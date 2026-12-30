class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        
        count = {}
        for s in arr:
            count[s] = count.get(s, 0) + 1
        
        for s in arr:
            if count[s] == 1:
                k -= 1
                
                if k == 0:
                    return s
                
        return ""
                   
arr = ["aaa","aa","a"]
k = 1
obj = Solution()
print(obj.kthDistinct(arr, k))