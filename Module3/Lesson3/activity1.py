a = input ("Enter a word: ")
a = a.lower()

for i in a:
    if i == "a":
        print ("A has been found.")
        break
    else:
        print ("A has not been found.")