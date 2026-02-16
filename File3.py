File=open("Text1.txt","r")
counter=0
contant=File.read()
colist=contant.split("\n")
for i in colist:
    if i:
        counter+=1
print("This is the number of lines in the file." ,counter)
File.close()
