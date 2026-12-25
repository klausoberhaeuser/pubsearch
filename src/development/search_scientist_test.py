from scientists_registry import search_scientists

results = search_scientists("Markus")

for i, scientist in enumerate(results):
    print(f"{i + 1}: {scientist['name']} ({scientist['openalex_id']})")

selection = int(input("Select scientist: ")) - 1

selected_scientist = results[selection]

print("Selected:", selected_scientist["name"])
