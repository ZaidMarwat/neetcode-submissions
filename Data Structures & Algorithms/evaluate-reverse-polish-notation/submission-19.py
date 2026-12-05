import operator

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        st = []
        oper = {
            "+": operator.add,
            "-": operator.sub,
            "*": operator.mul,
            "/": operator.truediv
        }

        for item in tokens:
            if item in ("*", "/", "+", "-"):
                second = st.pop()
                first = st.pop()
                st.append(int(oper[item](first, second)))
            else:
                st.append(int(item))
            
        return st.pop()