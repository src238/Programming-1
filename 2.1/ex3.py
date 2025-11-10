def palindrome_detector(unclean_string):
    clean_string = ''.join([char for char in unclean_string.lower() if char in "abcdefghijklmnopqrstuvwxyz"])
    return clean_string == clean_string[::-1]
