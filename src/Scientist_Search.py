import scientists_registry as sr
import sys

#----------------------
# Initialzing the script
#----------------------

print("This is the search script for all registered scientists.")

activate_search = input("Continue? (Y/n): ").strip().upper()

if activate_search != "Y":
    print("Search cancelled.")
    sys.exit()


#----------------------
# Selecting the mode
#----------------------

print("Continued")

def select_mode():

    print("\nWhat would you like to do?")
    print("1 - List all registered scientists")
    print("2 - Search for a scientist")
    print("0 - Exit")

    mode = input("Select an option: ").strip()

    if mode == "1":
        return "list"

    elif mode == "2":
        return "search"

    elif mode == "0":
        print("Search cancelled.")
        sys.exit()

    else:
        print("Invalid selection. Please try again.")
        return select_mode()

mode = select_mode()

# ----------------------
# Executing selected mode
# ----------------------

selected = None

if mode == "list":
    selected = sr.list_scientists()

elif mode == "search":

    query = input("Enter scientist name to search: ").strip()

    if not query:
        print("Please enter a name.")
        sys.exit()

    selected = sr.select_scientist(query)

# ----------------------
# Printing out result
# ----------------------

if selected:
    print("\nSelected scientist:")

    print(f"Name:        {selected['name']}")
    print(f"ORCID:       {selected['orcid']}")
    print(f"OpenAlex ID: {selected['openalex_id']}")

else:
    print("No scientist selected or found.")
