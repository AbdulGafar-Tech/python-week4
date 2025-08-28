#Error handling Lab 

#Ask user for the filename
filename = input("Enter the filename to read: ")

#Try opening the file 
try:
    with open(filename, "r") as infile:
    content = infile.read() 

#modify content: reverse content 
modified_content = content[::-1]

#Write to new file
with open("modified_" + filename "w") as outfile:
    outfile.write(modified_content)

    print("Modified file created: modified_" + filename)

except FileNotFoundError: 
    print("Error: The file does not exist.")

except PermissionError:
    print("Error: You don't have permission to read this file.")

except Exception as e:
    print(f"An unexpected error occurred: {e}")