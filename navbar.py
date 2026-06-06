# navbar.py - Navbar Bug Fix

def render_navbar(username=None):
    """
    Navbar rendering function
    BUG FIX: Navbar was not showing username after login
    Fixed by: Vaishnavi
    """
    
    nav_items = ["Home", "About", "Projects", "Contact"]
    
    print("=" * 40)
    print("MyApp Navigation")
    print("=" * 40)
    
    for item in nav_items:
        print(f"  > {item}")
    
    if username:
        print(f"\n  Logged in as: {username}")
    else:
        print("\n  [Login] [Sign Up]")
    
    print("=" * 40)

if __name__ == "__main__":
    print("Before fix:")
    render_navbar()
    
    print("\nAfter fix:")
    render_navbar("vaishnavi")