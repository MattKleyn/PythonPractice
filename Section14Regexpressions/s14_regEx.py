import re

pattern = re.compile(r"(^[a-zA-Z0-9$%#@]{8,}[0-9]$)")
string = 'mY4wes0mp4$$w0rD1'

a = re.fullmatch(pattern, string)
b = pattern.findall(string)
print(a)