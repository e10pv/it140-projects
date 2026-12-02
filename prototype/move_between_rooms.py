"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
      "Mansion Entrance": {"west": "Puzzle Room", "north": "Kitchen"},
    "Puzzle Room": {"east": "Mansion Entrance", "north": "West Wing"},
    "West Wing": {"south": "Puzzle Room", "north": "Office"},
    "Office": {"south": "West Wing", "east": "North Wing"},
    "North Wing": {"west": "Office", "east": "Lounge"},
    "Lounge": {"west": "North Wing", "south": "Dining Room"},
    "Dining Room": {"north": "Lounge", "west": "Kitchen"},
    "Kitchen": {"east": "Dining Room", "south": "Mansion Entrance"},
}

# TODO: Set the player's starting room for the simplified prototype.
current_room = "Mansion Entrance"
# TODO: Create the gameplay loop required by the milestone.
while current_room != "exit":
    print("\nYou are currently in the", current_room)
    command = input("Enter a direction (go north, go south, go east, go west) or exit: ")

    if command.lower() == "exit":
        current_room = "exit"

    elif command.lower().startswith("go "):
        direction = command.lower()[3:]

        if direction in rooms[current_room]:
            current_room = rooms[current_room][direction]
        else:
            print("Your cannot go that way!")

    else:
        print("Invalid command. Please try again.")

print("Thank you for playing The Last Course!"

# TODO: Run and debug all milestone cases in prototype/README.md.
