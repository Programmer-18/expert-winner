#Program to remove lines starting with any prefix

file1 = open("Codingal.txt", 
            "r")
file2 = open("CodingalUpdated.txt", 
            "w")

# reading each line from the file
for line in file1.readlines():

    # reading all lines that do not start with "coding"
    if not (line.startswith('Coding')):
        # printing the line that does not start with "coding"
        print(line)

        # storing only those lines that do not start with "coding" in the new file
        file2.write(line)

# closing the files
file1.close()
file2.close()

