from generate import generate_qr_code


def format_string(string):
    if not string.startswith("https://") or not string.startswith("http://"):
        string = "https://" + string

    return string

def format_filename(filename):
    if not filename.endswith(".png"):
        filename += ".png"
    
    return filename

while True:
    if input("Would you like to generate a QR code? (y/n): ").strip().lower() != 'y':
        break
    url = format_string(input("Enter the URL: ").strip())
    filename = format_filename(input("What would you like to name the file?: "))

    generate_qr_code(url, filename)