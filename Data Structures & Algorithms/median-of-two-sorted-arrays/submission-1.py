class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        # Make A the shorter array so j (below) never goes out of range
        A, B = nums1, nums2
        if len(A) > len(B):
            A, B = B, A

        total = len(A) + len(B)
        # Size of the left half. For an odd total, the left half gets the extra element
        half = (total + 1) // 2

        # Binary search over i = how many elements of A go in the left half
        l, r = 0, len(A)
        while l <= r:
            i = (l + r) // 2      # take i elements from A
            j = half - i          # so the rest of the left half comes from B

            # The 4 numbers touching the cuts.
            # If a side is empty, use -inf / +inf so comparisons still work
            Aleft  = A[i-1] if i > 0 else float("-inf")        # last A on the left
            Aright = A[i]   if i < len(A) else float("inf")    # first A on the right
            Bleft  = B[j-1] if j > 0 else float("-inf")        # last B on the left
            Bright = B[j]   if j < len(B) else float("inf")    # first B on the right

            # Valid cut: everything on the left is <= everything on the right.
            # Each array is sorted, so we only need to check the numbers at the cuts
            if Aleft <= Bright and Bleft <= Aright:
                if total % 2 == 1:
                    # Odd: median is the biggest number in the left half
                    return max(Aleft, Bleft)
                # Even: average of biggest-on-left and smallest-on-right
                return (max(Aleft, Bleft) + min(Aright, Bright)) / 2

            elif Aleft > Bright:
                # Took too many from A (its last left number is too big)
                # so take fewer from A: move the search left
                r = i - 1
            else:
                # Bleft > Aright: took too few from A
                # so take more from A: move the search right
                l = i + 1