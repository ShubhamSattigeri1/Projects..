# store_password.py
import keyring

# These MUST match the values in your main OTP script
service_name = "PythonEmailSenderOTP"
username = "sattigeriandsonspvtltd@gmail.com"

# IMPORTANT: You need to generate a 16-character App Password for your Gmail account.
# If you haven't, go to your Google Account Security settings -> 2-Step Verification -> App passwords.
# Your regular Gmail password WILL NOT WORK here.
app_password_to_store = input("Enter your Gmail App Password to store securely: ")

try:
    keyring.set_password(service_name, username, app_password_to_store)
    print(f"Password for {username} stored securely under service '{service_name}'.")
    print("You can now run your main OTP script.")
except Exception as e:
    print(f"Error storing password: {e}")