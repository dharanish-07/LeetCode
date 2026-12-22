class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        freq={}
        for i in s:
            freq[i]=freq.get(i,0)+1

        if len(freq)<=k:
            return 0

        frequencies=sorted(freq.values())
        deletions=0

        while len(frequencies)>k:
            deletions+=frequencies.pop(0)
        return deletions
