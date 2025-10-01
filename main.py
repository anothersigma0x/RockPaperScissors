import random

player_wins = 0
computer_wins = 0
choices = ["rock", "paper", "scissors"]

while player_wins < 2 and computer_wins < 2:
    print("\n=== Rock, Paper, Scissors ===")
    print(f"Current Score - Player: {player_wins}, Computer: {computer_wins}")
    
    # Pedir entrada al jugador con validación
    while True:
        player_choice = input("\nChoose rock, paper, or scissors: ").lower().strip()
        if player_choice in choices:
            break
        print("Invalid choice. Please choose rock, paper, or scissors.")

    # Elección de la computadora
    computer_choice = random.choice(choices)
    print(f"Computer chose: {computer_choice}")

    # Determinar el ganador
    if player_choice == computer_choice:
        winner = "Tie"
    elif (player_choice == "rock" and computer_choice == "scissors") or \
         (player_choice == "scissors" and computer_choice == "paper") or \
         (player_choice == "paper" and computer_choice == "rock"):
        winner = "Player"
    else:
        winner = "Computer"

    # Actualizar puntajes y mostrar resultado
    if winner == "Player":
        player_wins += 1
        print("You won!")
    elif winner == "Computer":
        computer_wins += 1
        print("Computer won!")
    else:
        print("It's a tie!")

# Mensaje final
print("\n=== Game Over! ===")
print(f"Final Score - Player: {player_wins}, Computer: {computer_wins}")
if player_wins > computer_wins:
    print("Congratulations! You won.")
else:
    print("Computer won!")