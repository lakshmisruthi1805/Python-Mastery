# Write a program where you are going to take mixed string from the user 
# sample input: 
# h1e2l3l4o5 

# sample output: 
# text: hello 
# numbers: 12345

mixed_string = input("Enter a random sequence of characters: ")
print("text:", mixed_string[::2])
print("numbers:" ,mixed_string[1::2])
