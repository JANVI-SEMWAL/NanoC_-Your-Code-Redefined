import sys
import re

code = sys.stdin.read()

print("SEMANTIC ANALYSIS OUTPUT")
print("------------------------")

variables = {}

decls = re.findall(r'int\s+(\w+)\s*=\s*(\d+)', code)

for name, value in decls:
    variables[name] = int(value)
    print(f"Variable '{name}' declared with value {value}")

expr = re.search(r'cout<<(\w+)\+(\w+)', code)

if expr:
    a, b = expr.groups()

    if a in variables and b in variables:
        print("Semantic check passed")
    else:
        print("Semantic Error: Undeclared variable")