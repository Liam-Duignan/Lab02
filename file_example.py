i = 1
with open('sample.txt' , 'r') as f:
    for line in f:
        print(str(i)+":"+line.strip())
        i = i+1
        