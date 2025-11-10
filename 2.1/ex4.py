def obfuscate(text):
    alphabet = "abcdefghijklmnopqrstuvwxyza"
    swapped = ' '.join("the" if word == "and" else "and" if word == "the" else word for word in text.split())
    capitolised = "".join(swapped[i].upper() if i%3 == 2 else swapped[i] for i in range(len(swapped)))
    reversed_fifth = ' '.join(word[::-1] if i%5 == 4 else word for i,word in enumerate(capitolised.split()))
    shifted = ' '.join("".join('a' if letter == 'z' else 'A' if letter == 'Z' else chr(ord(letter)+1)for letter in word) if i%2 == 1 else word for i,word in enumerate(capitolised.split()))
    return(shifted)
