class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        map = {}
        for i in range(len(nums)):
            if nums[i] in map:
                map[nums[i]] = map.get(nums[i], 0) + 1
            if nums[i] not in map:
                map[nums[i]] = 1
        return max(map, key=map.get)
            
        