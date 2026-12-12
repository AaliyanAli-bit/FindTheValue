data_records = {
    "name": "Aaliyan",
    "role": "Developer",
    "level": "Intermediate",
    "status": "Active",
    "score": 100
}

print("=== KEY LOOKUP PROGRAM ===")
print("Available keys:", list(data_records.keys()))
print("--------------------------")

search_key = input("Enter a key to find its value: ").strip().lower()

found = False
for key in data_records:
    if key.lower() == search_key:
        print(f"\nResult found!")
        print(f"Key: {key} -> Value: {data_records[key]}")
        found = True
        break

if not found:
    print(f"\nError: The key '{search_key}' does not exist in the dictionary.")