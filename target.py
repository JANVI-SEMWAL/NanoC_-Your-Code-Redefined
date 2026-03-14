import sys
import re

code = sys.stdin.read()

print("TARGET CODE")
print("-----------")

decls = dict(re.findall(r'int\s+(\w+)\s*=\s*(\d+)', code))

for var, val in decls.items():
    print(f"MOV {var}, {val}")

expr = re.search(r'cout<<(\w+)\+(\w+)', code)

if expr:
    a, b = expr.groups()
    print(f"ADD R1, {a}, {b}")
    print("PRINT R1")