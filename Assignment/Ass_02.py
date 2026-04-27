# Assignment - Name Card Generator
print("===== FINAL ASSIGNMENT: NAME CARD GENERATOR =====")

full_name = input("Enter full name: ").strip().title()
profession = input("Enter profession: ").strip().upper()
phone = input("Enter phone number: ").strip()
email = input("Enter email: ").strip()
city = input("Enter city: ").strip().title()

email_valid = "@" in email and "." in email
phone_valid = phone.isdigit() and len(phone) == 11

card_width = 45

print()
print("=" * card_width)
print(f"{'NAME CARD':^{card_width}}")
print("=" * card_width)
print(f"{'Name':<15}: {full_name}")
print(f"{'Profession':<15}: {profession}")
print(f"{'Phone':<15}: {phone}")
print(f"{'Email':<15}: {email}")
print(f"{'City':<15}: {city}")
print("-" * card_width)
print(f"{'Email Valid':<15}: {email_valid}")
print(f"{'Phone Valid':<15}: {phone_valid}")
print(f"{'Name Backwards':<15}: {full_name[::-1]}")
print(f"{'Name Characters':<15}: {len(full_name)}")
print("=" * card_width)

print()
print("Day 2 practice completed successfully!")