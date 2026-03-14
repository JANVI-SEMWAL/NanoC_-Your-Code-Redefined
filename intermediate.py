import sys
import re

code = sys.stdin.read()

print("INTERMEDIATE CODE")
print("-----------------")

decls = re.findall(r'int\s+(\w+)\s*=\s*(\d+)', code)

for name, value in decls:
    print(f"{name} = {value}")

expr = re.search(r'cout<<(\w+)\+(\w+)', code)

if expr:
    a, b = expr.groups()
    print(f"t1 = {a} + {b}")
    print("print t1")