class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        k2=Counter(nums).most_common(k)
        l1=[]
        for i in k2:
            l1.append(i[0])
        return l1
        