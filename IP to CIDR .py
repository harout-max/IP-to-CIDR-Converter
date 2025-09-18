print("Enter an IP:")
IP = str(input())
splitted = IP.split(".")
splitted_integers =  list(map(int , splitted))
def convert_to_binary(n):
    remainders = []
    while n > 0:
        remainders.insert(0,n % 2)
        n //= 2
    while len(remainders) < 8:
        remainders.insert(0, 0)

    return remainders

numbers_in_binary = []
for num in splitted_integers:
    numbers_in_binary.append(convert_to_binary(num))

string_binary = ""
for number in splitted_integers:
    for remainders in convert_to_binary(number):
        string_binary = string_binary + str(remainders)
    string_binary =string_binary + "."
full_conversion = IP + " ==> " +string_binary
print(full_conversion)