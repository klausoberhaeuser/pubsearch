from scientists_registry import select_scientist


def main():
    query = input("Enter scientist name to search: ").strip()

    if not query:
        print("Please enter a name.")
        return

    selected = select_scientist(query)

    if selected:
        print("\nSelected scientist:")
        print(f"Name:       {selected['name']}")
        print(f"ORCID:      {selected['orcid']}")
        print(f"OpenAlex ID: {selected['openalex_id']}")


if __name__ == "__main__":
    main()
