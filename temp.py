from logocipher_text import logo
print(logo)
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
text = input("Type your message:\n").lower()
shift = int(input("Type the shift number:\n"))

def encode_or_decode(text,shift):
    print(logo)
    cipher_text=""
    shift%=26
    if direction=="decode":
        shift*=-1
    for letter in text:
        shifted_index=alphabet.index(letter)+shift
        shifted_index%=len(alphabet)
        cipher_text+=alphabet[shifted_index]
    print(f"your {direction}d text is here:{cipher_text} ")
encode_or_decode(text,shift)