alphabet = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 
    'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z'
]
print(r"""
 ██████╗ █████╗ ███████╗███████╗ █████╗ ██████╗
██╔════╝██╔══██╗██╔════╝██╔════╝██╔══██╗██╔══██╗
██║     ███████║█████╗  ███████╗███████║██████╔╝
██║     ██╔══██║██╔══╝  ╚════██║██╔══██║██╔══██╗
╚██████╗██║  ██║███████╗███████║██║  ██║██║  ██║
 ╚═════╝╚═╝  ╚═╝╚══════╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝

 ██████╗██╗██████╗ ██╗  ██╗███████╗██████╗
██╔════╝██║██╔══██╗██║  ██║██╔════╝██╔══██╗
██║     ██║██████╔╝███████║█████╗  ██████╔╝
██║     ██║██╔═══╝ ██╔══██║██╔══╝  ██╔══██╗
╚██████╗██║██║     ██║  ██║███████╗██║  ██║
 ╚═════╝╚═╝╚═╝     ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝
""")
def ceaser_cipher(direction, message, shift):
    new = ""
    shift = int(shift)
    if direction == "decode":
            shift *= -1
    for i in message:
        if i in alphabet:
            ind = alphabet.index(i) + shift
            ind %= len(alphabet)
            new += alphabet[ind]
        else:
            new += i
    print(f"Your {direction}d message is: \n{new}")
    return input("Would you like to go again? Type 'yes' or 'no' \n").lower()

ans = "yes"

while ans == "yes":
    direction = input('Type "encode" to encrypt your message or "decode" to decrypt your message: \n').lower()
    message = input(f"What is the message that you would like to {direction}? \n").lower()
    st = input("What number would you like to shift the message by? \n")
    ans = ceaser_cipher(direction, message, st)

print("Thank You!")

# practice notes:
# def encrypt(og, shift):
#     new = ""
#     for i in og:
#         if i in alphabet:
#             ind = int(alphabet.index(i)) + int(shift)
#             ind %= len(alphabet)
#             new += alphabet[ind]
#         else:
#             new += i
#     print(f"Your encoded message is: \n{new}")

# def decrypt(og, shift):
#     new = ""
#     for i in og:
#         if i in alphabet:
#             ind = int(alphabet.index(i))  
#             new += alphabet[ind - int(shift)]
#         else:
#             new += i
#     print(f"Your decoded message is: \n{new}")