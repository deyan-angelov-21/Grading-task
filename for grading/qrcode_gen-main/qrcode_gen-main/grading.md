# QR Code Generator - Evaluation

## Functionality - 4.5/5
The program successfully generates QR codes and saves them as PNG images. It automatically adds HTTPS when the user enters a website without a protocol.The incorrect module import may prevent the program from running on some operating systems.

## Error Handling - 3.5/5
The program handles empty URL inputs and invalid Y/N choices correctly. However, it does not check whether the entered URL is valid. Invalid inputs such as random numbers or words still generate QR codes.

## Code Quality - 4/5
The code is organized, readable and seperated in diffrent files. Funcions and comments are used correctly. Line 1 of ui.py imports QRGEN instead of Qrgen, which can cause  issues. 

## Documentation - 4/5
The documentation explains the purpose of the program, libraries, how to install it and how to use it. It contains incorrect failnames in the instructions for running the program. It says to run main.py which is actually ui.py and also QRGEN.py should be Qrgen.py .

## Suggested Improvements -
Add URL validation.
Correct the module import
Correct the filenames in the documentation
Allow users to choose the output filename.

## Final Grade - 4/5