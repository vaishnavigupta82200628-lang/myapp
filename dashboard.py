# dashboard.py - User Dashboard Feature

def show_dashboard(username):
    """Display user dashboard with stats"""
    
    dashboard_data = {
        "vaishnavi": {
            "projects": 5,
            "commits": 23,
            "branches": 4,
            "followers": 10
        }
    }
    
    if username in dashboard_data:
        data = dashboard_data[username]
        print(f"Welcome to your Dashboard, {username}!")
        print(f"Projects  : {data['projects']}")
        print(f"Commits   : {data['commits']}")
        print(f"Branches  : {data['branches']}")
        print(f"Followers : {data['followers']}")
        return data
    else:
        print(f"No dashboard found for {username}")
        return None

if __name__ == "__main__":
    show_dashboard("vaishnavi")