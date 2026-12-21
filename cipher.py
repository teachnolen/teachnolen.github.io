# Caesar Cipher Encryption Program

# First, we need a string to store all 26 letters
alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# Ask the user for a message and convert it to uppercase
plaintext = input("Enter a word: ").upper()

# Ask the user how many positions to shift each letter
key = int(input("Enter your key: "))

# Create an empty string to store our encrypted message
ciphertext = ""

# We need a for loop to go through each letter
for letter in plaintext:

    # Check to see if the letter is in our alphabet
    if letter in alphabet:

        # Find the index of the plaintext letter
        p = alphabet.index(letter)

        # Use the Caesar cipher encryption formula
        # C = (P + K) mod 26
        # P = Plaintext letter index
        # K = Encryption key
        # C = Ciphertext letter index
        # Modulo allows us to wrap around the alphabet
        c = (p + key) % 26

        # Use the new index to find the encrypted letter
        # and add it to our ciphertext
        ciphertext += alphabet[c]

    # Keep spaces, numbers, and punctuation unchanged
    else:
        ciphertext += letter

# Display the encrypted message
print("Ciphertext:", ciphertext)
