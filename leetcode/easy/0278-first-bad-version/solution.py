# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        firstBadVersion = -1
        left = 1 
        right = n+1
        while left <= right:
            mid = (left+ right) // 2 
            if isBadVersion(mid):
                firstBadVersion = mid
                right = mid-1
            else:
                left = mid +1
        return firstBadVersion

        