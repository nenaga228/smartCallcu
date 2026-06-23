import math
import re

class CalculatorModel:
    def __init__(self):
        self.operators = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
        self.functions = {
            'sin': math.sin, 'cos': math.cos, 'tan': math.tan, 
            'sqrt': math.sqrt, 'log': math.log10, 'ln': math.log,
            'abs': math.fabs, 'exp': math.exp
        }
        self.constants = {'pi': math.pi, 'e': math.e}

    def _prepare_expression(self, expression):
        expr = expression.replace(" ", "").replace("(-", "(0-")
        if expr.startswith("-"):
            expr = "0" + expr
        return expr

    def _to_rpn(self, expression):
        output = []
        stack = []
        expr = self._prepare_expression(expression)
        tokens = re.findall(r'\d+\.\d+|\d+|[a-zA-Z]+|[-+*/^()]', expr)
        
        for token in tokens:
            if token.replace('.', '', 1).isdigit() or token == 'x':
                output.append(token)
            elif token in self.constants:
                output.append(str(self.constants[token]))
            elif token in self.functions:
                stack.append(token)
            elif token == '(':
                stack.append(token)
            elif token == ')':
                while stack and stack[-1] != '(':
                    output.append(stack.pop())
                if stack and stack[-1] == '(':
                    stack.pop()
                if stack and stack[-1] in self.functions:
                    output.append(stack.pop())
            elif token in self.operators:
                while (stack and stack[-1] in self.operators and 
                       self.operators[stack[-1]] >= self.operators[token]):
                    output.append(stack.pop())
                stack.append(token)
        while stack:
            output.append(stack.pop())
        return output

    def calculate(self, expression, x_val=0):
        try:
            rpn = self._to_rpn(expression)
            stack = []
            for token in rpn:
                if token == 'x':
                    stack.append(x_val)
                elif token.replace('.', '', 1).isdigit():
                    stack.append(float(token))
                elif token in self.operators:
                    if len(stack) < 2: return "Ошибка"
                    b = stack.pop()
                    a = stack.pop()
                    if token == '+': stack.append(a + b)
                    elif token == '-': stack.append(a - b)
                    elif token == '*': stack.append(a * b)
                    elif token == '/': stack.append(a / b if b != 0 else float('nan'))
                    elif token == '^': stack.append(a ** b)
                elif token in self.functions:
                    if not stack: return "Ошибка"
                    a = stack.pop()
                    if token == 'sqrt' and a < 0: stack.append(float('nan'))
                    elif (token == 'log' or token == 'ln') and a <= 0: stack.append(float('nan'))
                    else: stack.append(self.functions[token](a))
            return stack[0] if stack else "Ошибка"
        except Exception:
            return "Ошибка"

    def find_extrema(self, expression, x_vals):
        y_vals = []
        valid_x = []
        for x in x_vals:
            y = self.calculate(expression, x)
            if isinstance(y, (int, float)) and not math.isnan(y):
                y_vals.append(y)
                valid_x.append(x)
        
        if len(y_vals) < 3:
            return None, None
            
        max_points = []
        min_points = []
        
        for i in range(1, len(y_vals) - 1):
            if y_vals[i] > y_vals[i-1] and y_vals[i] > y_vals[i+1]:
                max_points.append((valid_x[i], y_vals[i]))
            elif y_vals[i] < y_vals[i-1] and y_vals[i] < y_vals[i+1]:
                min_points.append((valid_x[i], y_vals[i]))
                
        return min_points, max_points