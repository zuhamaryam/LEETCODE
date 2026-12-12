
class Solution:
    def isNumber(self, s: str) -> bool:

        digit = False
        dot = False
        exponent = False
        digit_after_e = True

        for i, ch in enumerate(s):

            if ch.isdigit():
                digit = True

                if exponent:
                    digit_after_e = True

            elif ch == '+' or ch == '-':

                if i > 0 and s[i - 1] not in 'eE':
                    return False

            elif ch == '.':

                if dot or exponent:
                    return False

                dot = True

            elif ch == 'e' or ch == 'E':

                if exponent or not digit:
                    return False

                exponent = True
                digit_after_e = False

            else:
                return False

        return digit and digit_after_e
