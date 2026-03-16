def is_palindrome(string):
    cleaned_string = string.replace(" ", "").lower()
    if cleaned_string == cleaned_string[::-1]:
        return True
    else:
        return False
string = "sir"
if is_palindrome(string):
    print(f'"{string}" is a palindrome.')
else:
    print(f'"{string}" is not a palindrome.')
