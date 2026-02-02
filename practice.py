import re

pattern = re.compile('this')
string = 'search this in this string buddy'

a = re.search(pattern, string)
b = pattern.findall(string)
print(b)