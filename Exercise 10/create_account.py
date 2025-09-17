def main():
    full_name = get_full_name()
    print()
    
    password = get_password()
    print()
    
    first_name = get_first_name(full_name)                

    email = get_email_address()

    phone_number = get_phone_number()

    zip_code = get_zip_code()
    print(f"Hi {first_name}, thanks for creating an account.\n"
          f"We'll text you confirmation code to this number:{phone_number}")
    
def get_full_name():
    while True:
        name = input("Enter full name:       ").strip()
        if " " in name:
            return name
        else:
            print("You must enter your full name.")
    
def get_first_name(full_name):
    index1 = full_name.find(" ")
    first_name = full_name[:index1]
    return first_name
    
def get_password():
    while True:
        digit = False
        cap_letter = False
        password = input("Enter password:        ").strip()
        for char in password:
            if char.isdigit():
                digit = True
            elif char.isupper():
                cap_letter = True
        if digit == False or cap_letter == False or len(password) < 8:
            print(f"Password must be 8 characters or more \n"
                  f"with at least one digit and one uppercase letter.")
        else:
            return password

def get_email_address():
    while True:
        email = input("Enter your email address: ")
        if email.endswith(".com") and "@" in email:
            break
        else:
            print("Invalid email. Please try again.")
    return email

def get_phone_number():
    while True:
        phone_number = input("Enter your phone number: ").strip()
        phone_number = phone_number.replace("-", "").replace("(", "").replace(")", "").replace(" ", "").replace(".", "")
        if phone_number.isdigit() and len(phone_number) == 10:
            return f"{phone_number[:3]}.{phone_number[3:6]}.{phone_number[6:]}" 
        else:
            print("Phone number must be digits and consist of 10 digits.")       
        
def get_zip_code():
    while True:
        zip_code = input("Enter zip code:").strip()
        zip_code = zip_code.replace("-", "").replace(" ", "")
        if len(zip_code) == 9 or len(zip_code) == 5:
            return zip_code
        else:
            print(f"Please enter a valid zip code.")
        

if __name__ == "__main__":
    main()
