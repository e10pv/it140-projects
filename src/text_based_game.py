"""Project Two starter for the student's text-based adventure game."""

# Ethan N. Parker-Victorio


def show_instructions():
    """Display the game objective and available commands."""
    print("The Last Course")
    print("Collect all 6 items before encountering The Cook.")
    print("Move commands: go north, go south, go east, go west")
    print("Collect items: get <item name>")
    pass


def show_status(current_room, inventory, rooms):
    """Display the player's current game status."""
     """Display the player's current game status."""
    print("\nYou are in the", current_room)
    print("Inventory:", inventory)

     if "item" in rooms[current_room]:
        print("You see:", rooms[current_room]["item"])

    print("----------------------")
    pass


def main():
    """Run the main gameplay loop."""
     rooms = {
        "Mansion Entrance": {
            "west": "Puzzle Room", "north": "Kitchen"
        },
        "Puzzle Room": {
            "east": "Mansion Entrance", "north": "West Wing",
            "item": "Map"
        },
        "West Wing": {
            "south": "Puzzle Room", "north": "Office",
            "item": "Stamp"
        },
        "Office": {
            "south": "West Wing", "east": "North Wing",
            "item": "Pistol"
        },
        "North Wing": {
            "west": "Office", "east": "Lounge",
            "item": "Body Armor"
        },
        "Lounge": {
            "west": "North Wing", "south": "Dining Room",
            "item": "Pistol Ammo"
        },
        "Dining Room": {
            "north": "Lounge", "west": "Kitchen",
            "item": "Knife"
        },
        "Kitchen": {
            "east": "Dining Room", "south": "Mansion Entrance"
        }
    }

    current_room = "Mansion Entrance"
    inventory = []

    show_instructions()

    while current_room != "Kitchen":
        show_status(current_room, inventory, rooms)

        command = input("Enter your move: ").strip().lower()
        command = command.split(maxsplit=1)

        if len(command) != 2:
            print("Invalid command.")
            continue

        action = command[0]
        target = command[1]

        if action == "go":
            if target in rooms[current_room] and target != "item":
                current_room = rooms[current_room][target]
            else:
                print("You cannot go that way.")

        elif action == "get":
            if "item" in rooms[current_room]:
                room_item = rooms[current_room]["item"]

                if target == room_item.lower():
                    inventory.append(room_item)
                    del rooms[current_room]["item"]
                    print("You collected:", room_item)
                else:
                    print("That item is not in this room.")
            else:
                print("There is no item to collect in this room.")

        else:
            print("Invalid command. Please try again.")

    print("\nYou are in the Kitchen.")
    print("You encounter The Cook!")

    if len(inventory) == 6:
        print("Congratulations! You collected all six items,")
        print("defeated The Cook, and escaped the mansion!")
    else:
        print("You did not collect all six items.")
        print("The Cook has made you his last course. GAME OVER!")

    print("Thanks for playing The Last Course!")
    pass


if __name__ == "__main__":
    main()
