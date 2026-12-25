#Input a word or sentence
string = input("Please enter any String : ")

reverse_string = ('')
#loop for printing in reverse 
for i in string:
    reverse_string = i + reverse_string
    
print("\nThe Original String = ", string)
print("The Reversed String = ", reverse_string)
