def display_arrays(names, averages):
    print("Names:")
    for i in range(len(names)):
        print(names[i])
    print()
    print("Batting averages:")
    for i in range(len(averages)):
        print(f"{averages[i]:.3f}")

def search_name(names, averages, last_name):
    found = False
    for i in range(len(names)):
        if names[i].lower() == last_name.lower():
            print(f"Last name: {names[i]}")
            print(f"Batting average: {averages[i]:.3f}")
            found = True
    if not found:
        print("Name not found")

names = []
averages = []

file = open("players.txt", "r")

for line in file:
    names.append(line.strip())
    averages.append(float(file.readline()))

file.close()

display_arrays(names, averages)

print()
response = input("Do you want to search for a player? (Yes/No): ")

while response.lower() == "yes":
    last_name = input("Enter the last name: ")
    search_name(names, averages, last_name)
    response = input("Do you want to search for another player? (Yes/No): ")
