#task-1
n=int(input("Type any number: "))
odd_list = [i for i in range(0,n) if i%2!=0]
print("Odd numbers:", odd_list)

#task-2
fruits=["apple","mango","cherry"]
capital_first_letter=[f.capitalize()for f in fruits]
print("Capitalized fruits:", capital_first_letter)