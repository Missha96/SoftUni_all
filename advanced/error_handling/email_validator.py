class NameTooShortError(Exception):
    pass
class MustContainAtSymbolError(Exception):
    pass
class InvalidDomainError(Exception):
    pass

DOMAINS = [".com", ".bg", ".org", ".net"]

line = input()
while line !=  "End":
    email = line
    if '@' not in email:
        raise MustContainAtSymbolError("Email must contain @")
    if len(email.split("@")[0]) <= 4:
        raise NameTooShortError('Name must be more than 4 characters')
    if "." + email.split(".")[1] not in DOMAINS:
        raise InvalidDomainError("Domain must be one of the following: .com, .bg, .org, .net")

    print('Email is valid')
    line = input()