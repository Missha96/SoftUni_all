class PasswordTooShortError(Exception):
    pass
class PasswordTooCommonError(Exception):
    pass
class PasswordNoSpecialCharactersError(Exception):
    pass
class PasswordContainsSpacesError(Exception):
    pass

def check_password_too_common(passw, specials):
    only_digits = passw.isdigit()
    only_letters = passw.isalpha()
    only_specials = all(ch in specials for ch in passw)
    return only_digits or only_letters or only_specials

SPECIALS = ["@", "*", "&", "%"]

command = input()
while command != "Done":
    password = command
    if len(password) < 8:
        raise PasswordTooShortError("Password must contain at least 8 characters")
    if check_password_too_common(password, SPECIALS):
        raise PasswordTooCommonError("Password must be a combination of digits, letters, and special characters")
    if not any(ch in SPECIALS for ch in password):
        raise PasswordNoSpecialCharactersError("Password must contain at least 1 special character")
    if " " in password:
        raise PasswordContainsSpacesError("Password must not contain empty spaces")
    print('Password is valid')
    command = input()