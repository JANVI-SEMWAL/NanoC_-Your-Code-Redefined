import sys
import re

code = sys.stdin.read()

print("SYNTAX ANALYSIS OUTPUT")
print("----------------------")

decl_pattern = r'int\s+\w+\s*=\s*\d+\s*;'
cout_pattern = r'cout<<\w+\+\w+<<endl;'

decls = re.findall(decl_pattern, code)
couts = re.findall(cout_pattern, code)

if decls:
    print("Variable declarations valid")

if couts:
    print("Output statement valid")

if decls and couts:
    print("Program is syntactically correct")
else:
    print("Syntax Error Detected")