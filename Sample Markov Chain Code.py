
import numpy as np
import random as rm

# Define the possible states
states = {-1: "Loss", 0: "Draw", 1: "Win"}

# Define a sample transition probability matrix
# Rows: Current state (Loss, Draw, Win)
# Columns: Next state probabilities (to Loss, to Draw, to Win)
# Example: from a Win (row 2), there's a 35% chance of the next game being a Loss,
# 10% a Draw, and 55% a Win.
transition_matrix = np.array([
     [0.65, 0.10, 0.25],  # From Loss
     [0.30, 0.50, 0.20],  # From Draw
     [0.35, 0.10, 0.55]   # From Win
    ])

def simulate_season(start_state, num_games):
     """
     Simulates a sequence of games using a Markov chain.
     """
     current_state = start_state
     sequence = [states[current_state]]
     points = 0

     state_to_index = {-1: 0, 0: 1, 1: 2}
                    
 
     for _ in range(num_games):
         if current_state == 1:
             points += 3
         elif current_state == 0:
             points += 1
             
         # Select the next state based on the current state's probabilities
         # Indexing uses current_state + 1 because state is -1, 0, 1
         probabilities = transition_matrix[current_state + 1]
         next_state = np.random.choice([-1, 0, 1], p=probabilities)
         
         current_state = next_state
         sequence.append(states[current_state])
         
     # Add points for the last game in the sequence
     if current_state == 1:
         points += 3
     elif current_state == 0:
         points += 1

     print(f"Simulated sequence: {' --> '.join(sequence)}")
     print(f"Total points over {num_games} games: {points}")
     print(f"Average points per game: {points / num_games:.2f}")
     user_input = input("Go again? Y/N")
     if user_input == 'Y':
         simulate_season(start_state=0, num_games=38)
     else:
         print('Program ended.')
 


simulate_season(start_state=0, num_games=38) 

