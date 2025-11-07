import math
from numerizer import numerize
from sympy import sympify, solve, integrate, diff, symbols

x = symbols('x')

def calculate(input_text: str):
    """
    A robust dispatcher for spoken and typed math expressions.
    Supports: plus, minus, into, divide, slash, add, subtract, multiply, etc.
    """

    def multiply(*args):
        product = 1
        for i in args:
            product *= i
        return product

    def divide(a, b):
        try:
            return a / b
        except:
            return "error"

    def factorial(n, _x=None):
        try:
            return math.factorial(n)
        except:
            return "Number should be a whole number"

    def subtract(a, b):
        return a - b

    def power(base, raised):
        return math.pow(base, raised)

    def log(x_val, base=None):
        try:
            if base is not None:
                return math.log(x_val, base)
            else:
                return math.log(x_val)
        except:
            return "undefined"

    def square_root(x_val, _n=None):
        try:
            return math.sqrt(x_val)
        except:
            return "square root of a negative number is not defined"

    # Normalize text and convert spoken math to symbols
    input_text = input_text.lower().strip()
    input_text = input_text.rstrip('.').replace(',', '')

    # Replace spoken math terms with operators
    replacements = {
        "plus": "+",
        "add": "+",
        "minus": "-",
        "subtract": "-",
        "into": "*",
        "times": "*",
        "x": "*",
        "multiply": "*",
        "multiplied by": "*",
        "divide": "/",
        "divided by": "/",
        "slash": "/",
        "by": "/",
        "raised to": "**",
        "power": "**",
        "square": "**2",
        "cube": "**3",
        "sqrt": "root",
    }

    for word, symbol in replacements.items():
        input_text = input_text.replace(word, symbol)

    text0 = input_text.split()

    # Convert word-numbers to digits
    numerals = [
        'one','two','three','four','five','six','seven','eight','nine','ten',
        'eleven','twelve','thirteen','fourteen','fifteen','sixteen','seventeen',
        'eighteen','nineteen','twenty','billion','million','hundred','thousand'
    ]

    for num in numerals:
        if num in text0:
            for i in range(len(text0)):
                try:
                    if not text0[i].isdigit():
                        text0[i] = numerize(text0[i])
                except:
                    pass

    text = None

    try:
        values = []

        # Integration
        if 'integrate' in input_text:
            expr = sympify(input_text.replace('integrate', ''))
            value = integrate(expr, x)
            text = f"Answer is : {value}"

        # Differentiation
        elif 'differentiate' in input_text:
            expr = sympify(input_text.replace('differentiate', ''))
            value = diff(expr, x)
            text = f"Answer is : {value}"

        # Evaluate equations
        elif 'evaluate' in input_text:
            expr = sympify(input_text.replace('evaluate', ''))
            roots = solve(expr)
            text = f"Answer is : {roots}"

        # Add / Plus
        elif '+' in input_text:
            for i in text0:
                if i.replace('.', '').isdigit():
                    values.append(float(i))
            text = f"Answer is : {sum(values)}"

        # Subtract / Minus
        elif '-' in input_text:
            for i in text0:
                if i.replace('.', '').isdigit():
                    values.append(float(i))
            if len(values) >= 2:
                text = f"Answer is : {subtract(values[0], values[1])}"
            else:
                text = "Error"

        # Multiply / Into / Times
        elif '*' in input_text:
            for i in text0:
                if i.replace('.', '').isdigit():
                    values.append(float(i))
            text = f"Answer is : {multiply(*values)}"

        # Divide / Slash / By
        elif '/' in input_text:
            for i in text0:
                if i.replace('.', '').isdigit():
                    values.append(float(i))
            if len(values) >= 2:
                text = f"Answer is : {divide(values[0], values[1])}"
            else:
                text = "Error"

        # Power / Raised to
        elif '**' in input_text:
            for i in text0:
                if i.replace('.', '').isdigit():
                    values.append(float(i))
            if len(values) >= 2:
                text = f"Answer is : {power(values[0], values[1])}"
            else:
                text = "Error"

        # Factorial
        elif 'factorial' in input_text:
            for i in text0:
                if i.replace('.', '').isdigit():
                    values.append(int(i))
            text = f"Answer is : {factorial(values[0])}"

        # Root
        elif 'root' in input_text:
            for i in text0:
                if i.replace('.', '').isdigit():
                    values.append(float(i))
            text = f"Answer is : {square_root(values[0])}"

        # Logarithm
        elif 'log' in input_text:
            for i in text0:
                if i.replace('.', '').isdigit():
                    values.append(float(i))
            if len(values) > 1:
                text = f"Answer is : {log(values[0], values[1])}"
            else:
                text = f"Answer is : {log(values[0])}"

        else:
            # Try simple eval if user typed a raw math expression like "2+3*5"
            try:
                result = eval(input_text)
                text = f"Answer is : {result}"
            except:
                text = "Error"

    except Exception as e:
        text = "Error"

        # ✅ Clean numeric results (remove unnecessary .0)
    if text.startswith("Answer is :"):
        try:
            value = text.split(":")[1].strip()
            # Convert "15.0" → "15" if it's an integer
            if value.replace('.', '', 1).isdigit():
                val = float(value)
                if val.is_integer():
                    val = int(val)
                text = f"Answer is : {val}"
        except:
            pass

    return text

