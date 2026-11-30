# Password Generator - Evaluation

## Functionality - 4.5/5
The program successfully checks the strength of the password and generates a new one if its not strong enough. It also gives the user the option to encrypt the password using Caesar Cipher.

## Error Handling - 3/5
The program handles weak passwords and password lengths below 12 characters correctly. However, if the user enters words or decimal numbers instead of integers for the password length or the shift number, the program crashes. It also does not handle invalid yes/no inputs correctly. For example if the user types YES not yes it skips encryption and it also crashesh if you type YES not yes for example in - how many characters do you want? question

## Code Quality - 4/5
The code is organized, readable and separated in different files. Functions are used correctly. Some function names in passgen.py are misspelled, such as password_strenght and caeser_sipher. The code also lacks comments explaining some parts of the program.

## Documentation - 4.5/5
The documentation explains the purpose of the program, its features, what each file does and how to run it. All filenames are correct. However, it could include an example of how to use the program.

## Suggested Improvements -
Add error handling for invalid number inputs.
Correct the spelling of the function names.
Add more comments to the code.
Improve the yes/no input validation.
Add an example in the documentation.

## Final Grade - 4/5    