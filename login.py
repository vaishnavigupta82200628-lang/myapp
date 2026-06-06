# login.py - User Login Feature

def login(username, password):
    """Simple login function"""
    valid_users = {
        "admin": "admin123",
        "vaishnavi": "pass456"
    }
    
    if username in valid_users and valid_users[username] == password:
        print(f"Welcome, {username}! Login successful.")
        return True
    else:
        print("Invalid username or password.")
        return False

if __name__ == "__main__":
    login("admin", "admin123")