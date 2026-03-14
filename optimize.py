import sys
import re

code = sys.stdin.read()

print("OPTIMIZED CODE")
print("--------------")

decls = dict(re.findall(r'int\s+(\w+)\s*=\s*(\d+)', code))

expr = re.search(r'cout<<(\w+)\+(\w+)', code)

if expr:
    a, b = expr.groups()

    if a in decls and b in decls:
        result = int(decls[a]) + int(decls[b])
        print(f"cout << {result} << endl;")