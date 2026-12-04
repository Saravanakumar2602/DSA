def merge(nums1: list[int], m: int, nums2: list[int], n: int) -> None:        
        l1 = m-1
        l2 = n-1

        L = (m+n)-1

        while l2 >= 0 :

            if nums1[l1] > nums2[l2] and l1 >= 0 :
                nums1[L] = nums1[l1]
                l1-=1
            else :
                nums1[L] = nums2[l2]
                l2-=1
            L-=1

nums1 = [1, 2, 3, 0, 0, 0]
m = 3
nums2 = [2, 5, 6]
n = 3

merge(nums1,m,nums2,n)
print(nums1)
