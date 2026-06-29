from kelly import kelly_criterion

probability = 0.75
odds = 2.0

bet_size = kelly_criterion(probability, odds)

print(f"Recommended Bet Size: {bet_size}%")