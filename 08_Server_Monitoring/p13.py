import os 
for root, dirs, files in os.walk(".\downloads"):
    print("Current Directory",root)
    print("Subdirectories",dirs)
    print("files",files)
    print("-"*10)
    # dirs.clear()