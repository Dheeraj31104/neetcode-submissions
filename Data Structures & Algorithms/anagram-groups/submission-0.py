class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        disct_list = defaultdict(list)
        for s in strs:
            key = ''.join(sorted(s))
            disct_list[key].append(s)
        return list(disct_list.values())

        