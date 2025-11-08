file_read = open('file.txt','r')
print("file in read mode -")
print(file_read.read())
file_read.close()

file_write = open('file.txt','w')
print("File in write mode.......")
file_write.write("Hi, im Liam im 9 years old")
file_write.close()

file_append = open('file.txt','a')
print("\n File in append mode.......")
file_append.write("Hi im a liam im 9 years old")
file_append.close()