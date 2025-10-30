# Bank Account Balance Program - Initial Version

# Ask the user for the initial balance
initial_balance = float(input("Enter Initial Balance: ₹"))

# Ask the user for the deposit amount
deposit_amount = float(input("Enter Deposit Amount: ₹"))

# Calculate and display new balance
new_balance = initial_balance + deposit_amount

print(f"New Balance after deposit: ₹{new_balance:.2f}")



# Ask for withdrawal amount
withdraw_amount = float(input("Enter Withdraw Amount: ₹"))

# Calculate final balance
final_balance = new_balance - withdraw_amount
print(f"Final Balance: ₹{final_balance:.2f}")