# 🕹️ Arcade Day Pass Tracker
#
# 1) Create variables to store:
#    - customer name
#    - number of passes
#    - tokens per pass
#    - price per pass
#    - tokens required per game

customer_name = 'Abbie'
number_of_passes = 10
tokens_per_pass = 3
price_per_pass = 4.5
tokens_required_per_game = 5
#
# 2) Calculate:
#    - total tokens
#    - total cost
#    - games available  (use 'floor division' to get a whole number)

total_tokens = number_of_passes * tokens_per_pass
total_cost = number_of_passes * price_per_pass
games_available = total_tokens // tokens_required_per_game

#
# 3) Print a summary with:
#    - customer name
#    - passes bought
#    - total tokens
#    - total cost
#    - games available

print(" ==== ARCADE RECEIPT ====")

print(f"Customer name: {customer_name}")
print(f"Passes bought: {number_of_passes}")
print(f"Total tokens: {total_tokens}")
print(f"Total cost: {total_cost}") 
print(f"Games available: {games_available}")

print(" ========================")