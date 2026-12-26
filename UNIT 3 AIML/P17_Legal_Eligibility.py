# Practical 17: Legal Eligibility Checker (rule based)

def check(age, citizen, has_licence_test):
    print("\n--- Result ---")
    print("Voting:    ", "Eligible" if age >= 18 and citizen else "Not eligible")
    print("Driving:   ", "Eligible" if age >= 18 and has_licence_test else "Not eligible")
    print("Employment:", "Eligible" if age >= 18 else "Not eligible")

age = int(input("Enter age: "))
citizen = input("Are you an Indian citizen? (yes/no): ").strip().lower() == "yes"
test = input("Have you passed the driving test? (yes/no): ").strip().lower() == "yes"
check(age, citizen, test)
