file = open("file.txt", "w")
content = "I love coding\n"
file.write(content.upper())

# reading the file "r"

file = open("file.txt", "r")
data = file.readline()
print(data)

# append using "a"
file = open("file.txt", "a")
file.write("Please invite Stella tou our coding coffee session\n")
file.write("We all love coding")

# try / except / finally
try: 
    file = open("file.txt", "r")
    content = file.read()
    print(content)

    # NOW we write the modified version into a new file
    new_file = open("modified_file.txt", "w")
    new_file.write(content.upper())
    

except FileNotFoundError:
  print("File Not Found")
  
finally:
   print("Operation complete")
   file.close()
