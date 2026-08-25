class Solution(object):
    def threeSumClosest(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        nums.sort()
        closest = nums[0] + nums[1] + nums[2]
        cur = 0
        for i in range(len(nums)):
            j = i + 1
            k = len(nums) - 1
            while j < k:
                cur = nums[i] + nums[j] + nums[k]
                #print([nums[i], nums[j], nums[k]], cur, closest)
                #print(target - cur, target - closest)
                if abs(target - cur) < abs(target - closest):
                    closest = cur
                if cur == target:
                    return cur
                if cur > target:
                    k -= 1
                elif cur < target:
                    j += 1
        return closest
