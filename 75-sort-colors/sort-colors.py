
class Solution(object):

    def heapify(self, nums, n, i):

        largest = i

        left = 2 * i + 1
        right = 2 * i + 2

        if left < n and nums[left] > nums[largest]:
            largest = left

        if right < n and nums[right] > nums[largest]:
            largest = right

        if largest != i:

            nums[i], nums[largest] = nums[largest], nums[i]

            self.heapify(nums, n, largest)

    def heap_sort(self, nums):

        n = len(nums)

        # Build Max Heap
        for i in range(n // 2 - 1, -1, -1):
            self.heapify(nums, n, i)

        # Extract elements
        for i in range(n - 1, 0, -1):

            nums[0], nums[i] = nums[i], nums[0]

            self.heapify(nums, i, 0)

    def sortColors(self, nums):

        self.heap_sort(nums)
