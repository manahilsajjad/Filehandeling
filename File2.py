file_read=open("Text1.txt","r")
print(file_read.read())
file_read.close()

file_write=open("Text1.txt","w")
file_write.write ("File in write more...")
file_write.write ("I love to bake.")
file_write.close()

file_append=open("Text1.txt","a")
file_append.write("\n File in append mode...")
file_append.write("I also love to play sports")
file_append.close()

