import Qrgen
from urllib.parse import urlparse
from qrcode.exceptions import DataOverflowError

def user_input():
    while True:
        user = input("Would you like to make a QR code to a site? Y/N: ").strip().upper()
        if user in ("Y", "N"):
            break
        print("Invalid choice. Please enter Y or N.")
    if user == "N":
        print("Okay, no QR code generated. Goodbye!")
        return
    while True:
        website = input("Enter the website URL: ").strip()
        if not website:
            print("Error: URL cannot be empty.")
            continue
        if not website.startswith(("http://", "https://")):
            website = "https://" + website
        try:
            url = urlparse(website)
            if not url.hostname or "." not in url.hostname or any(char.isspace() for char in website):
                print("Error: Invalid website URL.")
                continue
            output_file = Qrgen.generate_qr_code(website)
            print("Saved scannable PNG image to", output_file)
            break
        except ValueError:
            print("Error: Invalid URL.")
        except DataOverflowError:
            print("Error: URL is too long.")
        except OSError:
            print("Error: Could not save the QR code.")
            break

def main():
    user_input()

if __name__ == "__main__":
    main()  