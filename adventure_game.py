# Ask player name and choose path

print("💎 Welcome to Snehi's Treasure Adventure!")

def forest_path():
    print("Type River🌊 or Tree🌳")        
    choice=input("🌊 Follow the River or climb the Tree🌳 : ").lower()

    if choice=="river":
        print("🐊 A crocodile dragged you into the river. Game Over!")
        restart_game()
        
    elif choice=="tree":
        print("🏆You found the treasure!")
        restart_game()
    else:
        print("⚠️ Please select a valid option!")
        forest_path()

def cave_path():
    print("Type Light🕯️ or Dark🌑")
    choose=input("🕯️ Choose wisely: Light 🔥 or Dark🌑 : ").lower()
    
    if choose =="light":
        print("👑 You became the greatest explorer of all time!")
        restart_game()
    elif choose =="dark":
        print("👻 Darkness surrounded you forever...")
        restart_game()
    else:
        print("⚠️ Please select a valid option!")
        cave_path()


def restart_game():
    restart_choice = input("🌟 The adventure awaits! Play again? YES or NO: ").lower()
    if restart_choice=="yes":
        print("🔄 Restarting the adventure...")
        start_game()
    elif restart_choice=="no":
         print("👋 Thanks for playing Snehi's Adventure Game!")
    else:
        print("🚫 Oops! Choose one of the given options.")
        restart_game()


def start_game():
    player_name=input("Enter your name:")
    print(f"🧭 Welcome Explorer {player_name}!")
    print("Type Forest🌲 or Cave🕳️")
    options=input("🌲 Choose the Forest or enter the mysterious Cave 🕳️: ").lower()

    #options=input("Choose: Forest or Cave: ").lower()

    if options =="forest":
        print("\n🌳 Tall trees surround you as you enter the forest!")
        forest_path()
    elif options == "cave":
        print("\n🔥The cave feels cold and mysterious as you enter!")
        cave_path()
    else:
        print("🚫Oops! Choose one of the given options.")
        start_game()

start_game()

