from collections import Counter
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        word_count = Counter(arr)
        for word in arr:
            if word_count[word] == 1 and k >0:
                if k == 1:
                    return word
                else:
                    k-=1
            elif k == 0:
                return ""
        return ""
