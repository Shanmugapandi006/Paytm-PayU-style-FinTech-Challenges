"""Day 1: simple self-assessment for the Paytm FinTech learning challenge."""

print("=" * 55)
print("PAYTM FINTECH CHALLENGE - BASELINE ASSESSMENT")
print("=" * 55)

name = input("Enter your name: ").strip()
register_number = input("Enter your register number: ").strip()

print("\nRate your current level in each area:")
print("1 - Beginner")
print("2 - Developing")
print("3 - Confident")

areas = ["Python", "Logic and problem solving", "Data literacy"]
ratings = {}

for area in areas:
    while True:
        choice = input(f"{area} (1/2/3): ").strip()
        if choice in ("1", "2", "3"):
            ratings[area] = {"1": "Beginner", "2": "Developing", "3": "Confident"}[choice]
            break
        print("Please enter 1, 2 or 3.")

print("\nBASELINE RECORD")
print("Name:", name)
print("Register number:", register_number)
for area, level in ratings.items():
    print(f"{area}: {level}")

print("\nAssessment recorded. Save your actual responses in baseline_assessment.md.")
