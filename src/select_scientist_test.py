from scientists_registry import select_scientist

selected = select_scientist("Xhek")

if selected:
    print("\nSelected scientist:")
    print(selected["name"])
    print(selected["orcid"])
    print(selected["openalex_id"])