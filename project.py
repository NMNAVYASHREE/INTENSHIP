class Theater:
    def __init__(self, name, location, total_screens):
        self.name = name
        self.location = location
        self.total_screens = total_screens

theater_list = []

def display_theaters():
    """Display all theaters in the list."""
    if not theater_list:
        print("No theaters available.")
    else:
        print("\nTheaters List:")
        print(f"{'ID':<5} {'Name':<20} {'Location':<20} {'Total Screens':<15}")
        print("-" * 60)
        for idx, theater in enumerate(theater_list):
            print(f"{idx + 1:<5} {theater.name:<20} {theater.location:<20} {theater.total_screens:<15}")

def add_theater(name, location, total_screens):
    """Add a new theater to the list."""
    new_theater = Theater(name, location, total_screens)
    theater_list.append(new_theater)
    print(f"Theater '{name}' added successfully.")

def update_theater(index, name, location, total_screens):
    """Update an existing theater's details."""
    if index < 0 or index >= len(theater_list):
        print("Invalid theater index.")
        return
    theater_list[index].name = name
    theater_list[index].location = location
    theater_list[index].total_screens = total_screens
    print(f"Theater '{name}' updated successfully.")

def remove_theater(index):
    """Remove a theater from the list."""
    if index < 0 or index >= len(theater_list):
        print("Invalid theater index.")
        return
    removed_theater = theater_list.pop(index)
    print(f"Theater '{removed_theater.name}' removed successfully.")

def run_cli():
    """Run the command-line interface for the theater management."""
    while True:
        print("\nTheater Chain Management")
        print("1. Display Theaters")
        print("2. Add Theater")
        print("3. Update Theater")
        print("4. Remove Theater")
        print("5. Exit")
        
        choice = input("Select an option (1-5): ")

        if choice == '1':
            display_theaters()
        elif choice == '2':
            name = input("Enter Theater Name: ")
            location = input("Enter Location: ")
            try:
                total_screens = int(input("Enter Total Screens: "))
                if total_screens < 1:
                    print("Total screens must be at least 1.")
                    continue
                add_theater(name, location, total_screens)
            except ValueError:
                print("Invalid input. Please enter a valid number for total screens.")
        elif choice == '3':
            display_theaters()
            try:
                index = int(input("Select theater ID to update: ")) - 1
                if index < 0 or index >= len(theater_list):
                    print("Invalid ID. Please try again.")
                    continue
                name = input("Enter new Theater Name: ")
                location = input("Enter new Location: ")
                total_screens = int(input("Enter new Total Screens: "))
                update_theater(index, name, location, total_screens)
            except ValueError:
                print("Invalid input. Please enter a valid number for total screens.")
            except IndexError:
                print("Invalid ID. Please try again.")
        elif choice == '4':
            display_theaters()
            try:
                index = int(input("Select theater ID to remove: ")) - 1
                remove_theater(index)
            except ValueError:
                print("Invalid input. Please enter a valid number.")
            except IndexError:
                print("Invalid ID. Please try again.")
        elif choice == '5':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == '__main__':
    run_cli()