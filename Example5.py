import re

#pattern = r"\d+"       #for numbers
pattern =r"[A-Za-z]+"   #for words
text = "Order 123 was placed on 2023-05-01"

print(re.findall(pattern, text))