def is_palindrome(word):
    word = word.lower()
    reverse = ""

    for ch in word:
        reverse += ch 

    return word == reverse

print(is_palindrome("Madam"), is_palindrome("Lahore"))