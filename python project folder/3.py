# write to a file
file_obj=open("sec19.txt","w")
file_obj.write("sec-19")
file_obj.close()

# read from a file
file_obj=open("sec19.txt","r")
content=file_obj.read()
print(content)
file_obj.close()

# write to a file
file_obj=open("sec19.txt","a")
file_obj.write(" Engineering")
file_obj.close()
