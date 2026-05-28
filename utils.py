s='M'
class Solution:
    def romanToInt(self, s: str) -> int:
        ans=0
        print(s)
        if 'CM' in s:
            ans += 900
            s = s.replace('CM', '')

        if 'CD' in s:
            ans += 400
            s = s.replace('CD', '')

        if 'XC' in s:
            ans += 90
            s = s.replace('XC', '')

        if 'XL' in s:
            ans += 40
            s = s.replace('XL', '')

        if 'IX' in s:
            ans += 9
            s = s.replace('IX', '')

        if 'IV' in s:
            ans += 4
            s = s.replace('IV', '')
        print(s)
        for i in s:
                    if i=='M': ans+=1000
                    elif i=='D': ans+=500
                    elif i=='C': ans+=100
                    elif i=='L': ans+=50
                    elif i=='X': ans+=10
                    elif i=='V': ans+=5
                    elif i=='I': ans+=1
        print(ans)
        return(ans)
Solution().romanToInt(s)
#для каждых двух букв в числе