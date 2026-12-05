class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        
        st = []
        largest = 0
        for i, h in enumerate(heights):
            old_i = i
            while st and st[-1][1] >= h:
                old_i, old_h = st.pop()
                largest = max(largest, old_h*(i-old_i))
            st.append((old_i, h))
        
        n = len(heights)
        for i, h in st:
            largest = max(largest, h*(n-i))

        print(st)
        return largest
