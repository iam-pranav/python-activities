#input an integer value 
n = int(input("Enter any number, you want to find the sum from 1 to that number: "))
sum = 0

#Iterates for n+1 times: i=1 to n+1
for i in range(1, n+1): 
  sum = sum + i
  print("\nSum =", sum)
