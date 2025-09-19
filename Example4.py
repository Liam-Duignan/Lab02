import re

pattern = r"at"         #pattern to look for
text = "The cat sat on the mat."    #Text to check with pattern

matches = re.findall(pattern, text) # finds the pattern in the text
print(matches)