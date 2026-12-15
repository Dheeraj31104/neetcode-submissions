class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}
        for i , x  in enumerate(nums):
            req = target - x
            if req in map:
                return [map[req],i]
            map[x]= i