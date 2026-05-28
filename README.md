# Password Strength Checker

A command-line tool that checks the strength of a password and provides feedback on how it can be improved.

## Features

- Rates passwords as Weak, Medium or Strong
- Checks for uppercase letters, lowercase letters, numbers and symbols
- Checks the password length
- Tells the user exactly what is missing to make the password stronger
- Allows the user to check multiple passwords in succession (type 'q' to exit)

## How to Run It

1. Ensure Python 3 is installed
2. Clone this repository:

```bash
git clone https://github.com/KananHeybatov/password-strength-checker.git
```

3. Navigate to the directory and run the file:

```bash
python password_checker.py
```

## How Does It Work?

The programme examines each character in the password individually, checking for uppercase letters, lowercase letters, numbers and symbols. It calculates a score based on how many of these are present, then combines this with the password length to determine whether the password is Weak, Medium or Strong. It also provides specific feedback on any missing elements in the password.

## What I've Learnt

- Iterating through strings character by character
- Using string methods such as `isupper()`, `islower()` and `isdigit()`
- Identifying symbols using `not char.isalpha()` and `not char.isdigit()`
- Creating a conditional scoring system
- Using a `while True` loop to repeat the programme
  
## Possible Improvements

- Adding a visual rating bar
- Comparing against a list of common weak passwords
- Hiding the password input so it does not appear on screen
- Providing an estimated time to crack the password

## Author

Kanan Heybatov — 2026
