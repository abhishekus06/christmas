import time
import sys

def celebrate_christmas(name):
    # The design of the tree
    tree_height = 10
    
    print("\n" + " " * 15 + "🎄 Booting Christmas.exe...")
    time.sleep(1.5)
    print("\n")

    # Building the tree
    for i in range(tree_height):
        # Calculate spaces and stars
        spaces = " " * (tree_height - i)
        stars = "⭐" if i == 0 else "*" * (2 * i + 1)
        
        # Add some "ornaments" randomly
        if i > 0:
            stars = stars.replace("*", "🔴", 1).replace("*", "⚪", 1)
            stars = stars.replace("*", "💚")
        
        print(f"{spaces}{stars}")
        time.sleep(0.2) # Creates a drawing effect

    # The trunk
    for _ in range(2):
        print(" " * tree_height + " brown ")

    print("\n" + "="*30)
    
    # The personalized message with a typing effect
    message = f"Merry Christmas, {name}! ✨\nI hope your day is as wonderful as you are."
    
    for char in message:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.1)
    
    print("\n" + "="*30 + "\n")

# Put her name here!
celebrate_christmas("[Her Name]")