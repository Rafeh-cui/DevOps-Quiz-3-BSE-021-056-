# script.py
def greet_user(name):
    return f"Hello, {name}! Welcome to Jenkins Pipeline Demo."

if __name__ == "__main__":
    user_name = input("Enter your name: ")
    message = greet_user(user_name)
    print(message)
