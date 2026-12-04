def reversePairs(nums: list[int]) -> int:
        n = len(nums)
        if n < 2:
            return 0

        temp = [0] * n

        def merge(start: int, mid: int, end: int) -> int:
            count = 0
            j = mid + 1

            for i in range(start, mid + 1):
                while j <= end and nums[i] > 2 * nums[j]:
                    j += 1
                count += j - (mid + 1)

            i = start
            j = mid + 1
            k = start

            while i <= mid and j <= end:
                if nums[i] <= nums[j]:
                    temp[k] = nums[i]
                    i += 1
                else:
                    temp[k] = nums[j]
                    j += 1
                k += 1

            while i <= mid:
                temp[k] = nums[i]
                i += 1
                k += 1

            while j <= end:
                temp[k] = nums[j]
                j += 1
                k += 1

            nums[start : end + 1] = temp[start : end + 1]
            return count

        def mergeSort(start: int, end: int) -> int:
            if start >= end:
                return 0
            mid = start + (end - start) // 2
            return (
                mergeSort(start, mid)
                + mergeSort(mid + 1, end)
                + merge(start, mid, end)
            )

        return mergeSort(0, n - 1)


nums = [1,3,2,3,1]
print(reversePairs(nums))
