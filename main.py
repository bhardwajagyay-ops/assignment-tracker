while True:
	print("\n===== Assignment Tracker =====")
	print("1. Add assignment")
	print("2. View assignments")
	print("3. Remove assignment")
	print("4. Mark assignment as completed")
	print("5. Quit")

	choice = input("Enter your choice: ")

	if choice == "5":
		print("Goodbye!")
		break
	elif choice in ["1", "2", "3", "4"]:
		print("Feature coming soon!")
	else:
		print("Invalid choice. Please try again.")