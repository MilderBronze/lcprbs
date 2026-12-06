class Solution:
    def resultingString(self, s: str) -> str:
        n = len(s)
        if n == 1:
            return s
        arr = [True] * n
        lptr, rptr = 0, 1
        truth_list = []
        while (lptr < n and rptr < n):
            ord_lptr = ord(s[lptr]) - ord('a')
            ord_rptr = ord(s[rptr]) - ord('a')

            if (s[lptr] == "a" and s[rptr] == "z") or (s[lptr] == "z" and s[rptr] == "a") or abs(ord_lptr - ord_rptr) == 1:
                arr[lptr] = False
                arr[rptr] = False
                if len(truth_list) == 0:
                    lptr = rptr + 1
                    rptr += 2
                else:
                    lptr = truth_list.pop()
                    rptr += 1

            else:
                truth_list.append(lptr)
                lptr = rptr
                rptr += 1

        new_s = ""
        for i in range(0, n):
            if arr[i]:
                new_s += s[i]
        return new_s