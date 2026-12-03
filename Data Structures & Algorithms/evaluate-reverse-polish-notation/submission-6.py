class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for ele in tokens:
            if ele in {'+', '-', '*', '/'}:
                n2 = stack.pop()
                n1 = stack.pop()
                if ele == '+':
                    r = n1 + n2
                elif ele == '-':
                    r = n1 - n2
                elif ele == '*':
                    r = n1 * n2
                else:
                    r = int(n1 / n2) 
                stack.append(r)
            else:
                stack.append(int(ele))  
        return stack[0]