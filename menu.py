running: bool = True
while running:
    menu = input("Enter your choice (calculator/rock paper scissors/statement/exit): ")
    #The user can choose between calculator, rock paper scissors, or exit the program. If the user does not chose to continue in one of the activitys they are brought back here.
    
    if menu == "calculator":
        running: bool = True
        while running:
            # Perform calculator operations
            num1 = float(input("Enter the first number: "))
            operator = input("Enter the operation (+, -, *, /): ")
            num2 = float(input("Enter the second number: "))

            if operator == "+":
                result = num1 + num2
            elif operator == "-":
                result = num1 - num2
            elif operator == "*":
                result = num1 * num2
            elif operator == "/":
                if num2 != 0:
                    result = num1 / num2
                else:
                    print("Error: Division by zero is not allowed.")
                    result = None
            else:
                print("Error: Invalid operator.")
                result = None

            if result is not None:
                print(f"{num1} {operator} {num2} = {result}")

                prompt = input("Do you want to perform another calculation? (yes/no): ")
                if prompt.lower() == "no":
                    print("Returning to the main menu.")
                    break
                if prompt.lower() == "yes":
                    continue

    elif menu == "rock paper scissors":
        running: bool = True
        while running:
            import random

            choices = ["rock", "paper", "scissors"]
            user_choice = input("Enter your choice (rock/paper/scissors): ").lower()
            computer_choice = random.choice(choices)

            if user_choice not in choices:
                print("Cheating is not allowed. Please try again.")
                continue

            print(f"You chose: {user_choice}")
            print(f"Computer chose: {computer_choice}")

            if user_choice == computer_choice:
                print("It's a tie!")
            elif (user_choice == "rock" and computer_choice == "scissors") or \
                 (user_choice == "paper" and computer_choice == "rock") or \
                 (user_choice == "scissors" and computer_choice == "paper"):
                print("You win!")
            else:
                print("Computer wins!")
            prompt = input("Do you want to play again? (yes/no): ")
            if prompt.lower() == "no":
                print("Returning to the main menu.")
                break
            if prompt.lower() == "yes":
                continue

    elif menu == "statement":
        print("This is a statement. You can add any message or information here.")

    elif menu == "exit":
        exit_choice = input("Are you sure you want to exit? (yes/no): ")
        if exit_choice.lower() == "yes":
            print("Exiting the program. Goodbye!")
            break
        if exit_choice.lower() == "no":
            print("Returning to the main menu.")
            continue

    else:
        print("Invalid choice. Please try again.")