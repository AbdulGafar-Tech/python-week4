# file read and write 

#Read from an existing file
with open("input.txt", "r") as infile:
    content = infile.read() 

#modify the content (e.g make everything uppercase)
modified_content = content.upper() 

#write the modified content to a new file 
with open("output,txt" "w") as outfile:
    outfile.write(modified_content)

print("File has been read, modified and saved as output.txt!")