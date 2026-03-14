import sys
import re

code = sys.stdin.read()

print("LEXICAL ANALYSIS OUTPUT")
print("-----------------------")

keywords = {"int", "cout", "endl"}
operators = {"=", "+", "<<", ">>"}
symbols = {";", "(", ")"}

tokens = re.findall(r'\w+|<<|>>|[=+;()]', code)

for token in tokens:
    if token in keywords:
        print("Keyword :", token)
    elif token in operators:
        print("Operator :", token)
    elif token in symbols:
        print("Symbol :", token)
    elif token.isdigit():
        print("Number :", token)
    else:
        print("Identifier :", token)