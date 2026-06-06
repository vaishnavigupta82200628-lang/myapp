# profile.py - User Profile Feature

def get_profile(username):
    """Get user profile details"""
    profiles = {
        "vaishnavi": {
            "name": "vaishnavi Gupta",
            "email": "vaishnavi@example.com",
            "location": "Dehradun, India",
            "bio": "Learning Git and GitHub!"
        }
    }

    if username in profiles:
        profile = profiles[username]
        print(f"Name     : {profile['name']}")
        print(f"Email    : {profile['email']}")
        print(f"Location : {profile['location']}")
        print(f"Bio      : {profile['bio']}")
        return profile
    else:
        print(f"Profile not found for {username}")
        return None

if __name__ == "__main__":
    get_profile("vaishnavi")