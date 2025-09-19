import re
ips = []
with open('auth.log' , 'r') as f:
    for line in f:
        text = (line)
        pattern = r"\d+\.\d+\.\d+\.\d+"    
        found = re.findall(pattern, text)
        for ip in found:
            ips.append(ip)

print(ips)

# Convert to a set to remove duplicates
unique_ips = set(ips)

# Print each unique IP
print("Unique IPs:")
for ip in unique_ips:
    print(ip)

with open('unique_ips.txt', 'w') as e:
    for line in unique_ips:
        e.write(line + '\n')