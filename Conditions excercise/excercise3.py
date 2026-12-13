# Pet Food Recommendation
pet = input("Enter pet species (Dog/Cat): ").lower()
age = int(input("Enter pet age: "))

if pet == "dog":
    if age < 2:
        print("Puppy food")
    else:
        print("Adult dog food")

elif pet == "cat":
    if age > 5:
        print("Senior cat food")
    else:
        print("Regular cat food")

else:
    print("Pet species not supported")
