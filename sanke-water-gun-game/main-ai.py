import random

def convert_to_letter(choice):
  """Convert full word or letter to single letter (s, w, g)"""
  choice = choice.lower().strip()
  if choice in ['s', 'snake']:
    return 's'
  elif choice in ['w', 'water']:
    return 'w'
  elif choice in ['g', 'gun']:
    return 'g'
  else:
    return None

def get_valid_input():
  """Get and validate user input, keep asking until valid"""
  while True:
    user_input = input("\nYour turn to choose (snake/s, water/w, gun/g): ").lower().strip()
    converted = convert_to_letter(user_input)
    
    if converted is None:
      print("❌ Invalid choice! Please enter 'snake' (or 's'), 'water' (or 'w'), or 'gun' (or 'g').")
      continue
    return converted

def game_win(user, computer):
  if user == computer:
    return None

  # snake vs water
  if user == 's' and computer == 'w':
    return True
  if user == 'w' and computer == 's':
    return False
  
  # water vs gun
  if user == 'w' and computer == 'g':
    return True
  if user == 'g' and computer == 'w':
    return False
  
  # gun vs snake
  if user == 'g' and computer == 's':
    return True
  if user == 's' and computer == 'g':
    return False

def get_computer_choice():
  """Generate random computer choice"""
  rand_no = random.randint(1, 3)
  if rand_no == 1:
    return 's'
  elif rand_no == 2:
    return 'w'
  else:
    return 'g'

def display_choice(choice):
  """Convert letter to full word for display"""
  if choice == 's':
    return 'Snake'
  elif choice == 'w':
    return 'Water'
  elif choice == 'g':
    return 'Gun'

# Main Game Loop
print("="*50)
print("🎮 Welcome to Snake-Water-Gun Game!")
print("="*50)

user_wins = 0
computer_wins = 0
draws = 0

while True:
  user = get_valid_input()
  computer = get_computer_choice()
  
  result = game_win(user, computer)
  
  print(f'\nYou choose: {display_choice(user)}')
  print(f'Computer choose: {display_choice(computer)}')
  
  if result is None:
    print("🤝 Match is Draw!")
    draws += 1
  elif result == True:
    print("🎉 You Win!")
    user_wins += 1
  else:
    print("💻 Computer Wins!")
    computer_wins += 1
  
  # Display current score
  print(f"\n📊 Score - You: {user_wins} | Computer: {computer_wins} | Draws: {draws}")
  
  # Ask to play again
  play_again = input("\nDo you want to play another round? (yes/y or no/n): ").lower().strip()
  if play_again not in ['yes', 'y']:
    break

# Final Statistics
print("\n" + "="*50)
print("🏆 FINAL SCORE 🏆")
print("="*50)
print(f"Your Wins: {user_wins}")
print(f"Computer Wins: {computer_wins}")
print(f"Draws: {draws}")
print(f"Total Games: {user_wins + computer_wins + draws}")

if user_wins > computer_wins:
  print("\n🥇 Congratulations! You are the Champion! 🥇")
elif computer_wins > user_wins:
  print("\n🤖 Computer is the Champion! Better luck next time!")
else:
  print("\n⚖️ It's Balanced! Both are equally skilled!")
print("="*50)
