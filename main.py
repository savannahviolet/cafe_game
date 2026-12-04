def main():
    print("Welcome to Cafe Game!")


#Player choices
print("1. Buy Products")
print("2. Cafe Satus")
print("3. End Day")
print("4. Quit Game")

player_choice  = input("Choose an option: ")

if player_choice == "1":
    print ("Buy products selected")

elif player_choice == "2":
    print("Cafe Satus selected")

elif player_choice == "3":
    print("Day ended")

elif player_choice == "4":
    print("Goodbye!")

else:
    print("Invalid choice. Please chose a number from 1-4") 


if __name__ == "__main__":
    main()
    
