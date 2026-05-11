
command=""
while command != "quit":
    command  =input("Enter command: ").lower()
    if command =="start":
        print("car started...")
            
    elif command == "stop":
        print("car stopped...")
            
    elif command == "quit":
        print("quitting game...")
        break
    elif command =="help":
        print("""start - to start the game
stop - to stop the game
quit - to quit the game""")      
    else:
        print("Hey i don't understand that man....")
