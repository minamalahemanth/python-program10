try:
    file=open("myfile.txt","R")
except IOError:
    print("Error:unable to read the file!")
finally:
    file.close()
