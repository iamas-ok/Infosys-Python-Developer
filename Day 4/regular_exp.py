import re
pattern = r"[a-z]\d+"
text = "a123"
match = re.match(pattern,text)
print(bool(match))

pattern = r"Batman|superman"
text = "i have met batman"
match = re.search(pattern,text)
print(f"match found : {bool(match)}")

pattern = r"foo(?=bar)"
text = "foobar"
match = re.match(pattern,text)
print(f"match found : {bool(match)}")