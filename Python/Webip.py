import socket #Python liabrary to get the IP address of a website

# Get the IP address of a website from user input(CMD)
website = input("Enter Website (e.g Google.com:)")

# Get the IP address of the website using socket.gethostbyname()
ip = socket.gethostbyname(website)

# Output
print(f"The IP address of {website} is: {ip}")  