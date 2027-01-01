from scientists_registry import list_scientists

selected = list_scientists()

if selected:
    print("\nSelected scientist:")
    print(f"Name:        {selected['name']}")
    print(f"ORCID:       {selected['orcid']}")
    print(f"OpenAlex ID: {selected['openalex_id']}")