#with open('output.txt', 'w') as f: #open output and 'w' (write)
#    f.write("This is a new file. \n")
#    f.write("It has two lines. \n")


#Task1.3
with open('sample.txt', 'r') as f:
    with open('copy.txt' , 'w') as e:
        for line in f:
            e.write(line)
