import time

word = "WINE" # Start with WINE
while True:
    if "WINE" in word:
        word = word.replace("WINE", "WINE Is Not an Emulator") # Expand the very recursive thingy
        print(word)
        time.sleep(0.1) # Delete this line if you wanna crash your computer ig
        print() # Just a new line