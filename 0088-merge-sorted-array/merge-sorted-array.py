class Solution(object):
    def merge(self, nums1, m, nums2, n):
        """
        :type nums1: List[int]
        :type m: int
        :type nums2: List[int]
        :type n: int
        :rtype: None Do not return anything, modify nums1 in-place instead.
        """
        p_nums1 = 0 
        p_nums2 = 0 
        temp = [0] * (m + n)

        for i in range(m + n):
            if p_nums2 >= n:
                temp[i] = nums1[p_nums1]
                p_nums1 += 1
            elif p_nums1 >= m:
                temp[i] = nums2[p_nums2]
                p_nums2 += 1
            elif nums1[p_nums1] > nums2[p_nums2]:
                temp[i] = nums2[p_nums2]
                p_nums2 += 1
            else:
                temp[i] = nums1[p_nums1]
                p_nums1 += 1

        nums1[:] = temp