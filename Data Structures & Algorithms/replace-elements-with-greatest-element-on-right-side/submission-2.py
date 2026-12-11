class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        n = len(arr)
        new_arr = [-1] * n
        max_val = -1
        for i in range(n - 1, -1, -1):
            new_arr[i] = max_val
            if arr[i] > max_val:
                max_val = arr[i]
        return new_arr