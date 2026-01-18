import re

pattern=r"[A-Z]yclone"
text='''
Dyclone A Regular Expression (Regex) is a pattern 
used to search, match,Cyclone cyclone cyclone split, or replace text.
In Python, regex is handled 
using the built-in module: re
'''

# match=re.search(pattern,text)
# print(match)

matches=re.finditer(pattern,text)
for match in matches:
    print(match.span())
    print(match[match.span()[0]:match.span()[1]])
    
