class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        state = [False] * 101
        
        for b in bulbs:
            state[b] = not state[b]
            
        return [i for i in range(1, 101) if state[i]]
