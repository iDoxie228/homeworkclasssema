class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0
    
    def push(self, item):
        self.items.append(item)

    def pop(self):
        top_item = self.items.pop()
        return top_item
    
    def peek(self):
        return self.items[-1]
    
    def size(self):
        return len(self.items)
    
def brackets_balance(brackets):
    stack = Stack()
    for bracket in brackets: 
        if bracket in '([{':
            stack.push(bracket)
        if bracket in ')]}':
            if stack.is_empty():
                return 'Несбалансированно'
            
            top = stack.pop()
            if (top == '(' and bracket != ')') or \
                (top == '[' and bracket != ']') or \
                (top == '{' and bracket != '}'):
                return 'Несбалансированно'
            
    return 'Сбалансированно' if stack.is_empty() else 'Несбалансированно'
            

                

        
        
        
print(brackets_balance("[[[[((((({{{{{{{{{{()}}}}}}}}}})))))]]]]"))
print(brackets_balance("({[([{{{{{{{()}}}}}}}])]})"))
print(brackets_balance("((((((()()()()((()()()()()()()()()()()()()()())))))))))"))
print(brackets_balance('()()()()()()()()({{}{}{}{}{}{}{}{}{}{}{})()()()()()({][][][][]})})'))
# s = Stack()
# s.push('[')
# s.push(']')
# s.push(')')
# s.push('{')
# s.push('[')
# s.push('(')
# s.push('[')
# print(s.is_empty())
# print(s.size())
# print(s.pop())
# print(s.peek())
# print(s.size())



