while True:
    password = input("Enter a password: (q to quit) ")
    if password == "q":
        break

    has_upper = False
    has_lower = False
    has_digit = False
    has_symbol = False

    for char in password:
        if char.isupper():
            has_upper = True
        if char.islower():
            has_lower = True
        if char.isdigit():
            has_digit = True
        if not char.isalpha() and not char.isdigit():
            has_symbol = True

    score = 0
    if has_upper:
        score += 1
    if has_lower:
        score += 1
    if has_digit:
        score += 1
    if has_symbol:
        score += 1

    if score >= 3 and len(password) >= 8:
        print("Strong")

    elif score >= 2 and len(password) >= 6:
        print("Medium")

    else:
        print("Weak")

    if not has_upper:
        print("Add an uppercase letter")
    if not has_digit:
        print("Add a number")
    if not has_lower:
        print("Add a lowercase letter")
    if not has_symbol:
        print("Add a symbol")
    if len(password) < 8:
        print("Make it at least 8 characters")