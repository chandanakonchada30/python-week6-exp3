#24331A05E2
#determines whether a given string is palindrome or not
def is_palindrome(s):
    return s == s[::-1]
word = input("Enter a word: ")
if is_palindrome(word):
    print("It is a palindrome!")
else:
    print("It is not a palindrome.")