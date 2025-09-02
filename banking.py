"""
Bank Account Simulation

Task:
- Manage simple bank accounts.
- Store accounts in dictionary { "account_number": {"name": str, "balance": float} }
- Deposit, withdraw, transfer between accounts.
- Use *args for batch deposits/withdrawals.
- Use **kwargs for flexible account creation (e.g., overdraft_limit).

// NOT FOR THIS TASK
Future OOP Extension:
- BankAccount class with methods deposit(), withdraw(), transfer().
- Bank class to manage all accounts.
"""

# Dictionary to store all accounts
accounts = {}

def create_account(account_number, name, **kwargs):
    """Create an account with optional features like overdraft_limit."""
    if account_number in accounts:
        return f"Account {account_number} already exists!"
    
    accounts[account_number] = {
        "name": name,
        "balance": 0.0
    }
    # Add any optional parameters like overdraft_limit
    for key, value in kwargs.items():
        accounts[account_number][key] = value
    
    return f"Account {account_number} created for {name}."

def deposit(account_number, amount):
    """Deposit money into account."""
    if account_number not in accounts:
        return "Account not found!"
    
    accounts[account_number]["balance"] += amount
    return f"Deposited {amount} into {accounts[account_number]['name']}'s account."

def batch_deposit(*args):
    """Deposit into multiple accounts using *args as tuples (account_number, amount)."""
    for acc, amount in args:
        if acc in accounts:
            accounts[acc]["balance"] += amount
            print(f"Deposited {amount} into {accounts[acc]['name']}'s account.")
        else:
            print(f"Account {acc} not found!")

def withdraw(account_number, amount):
    """Withdraw money if balance is sufficient."""
    if account_number not in accounts:
        return "Account not found!"
    
    if accounts[account_number]["balance"] >= amount:
        accounts[account_number]["balance"] -= amount
        return f"Withdrew {amount} from {accounts[account_number]['name']}'s account."
    else:
        return "Insufficient funds!"

def transfer(from_acc, to_acc, amount):
    """Transfer money between accounts if funds are sufficient."""
    if from_acc not in accounts or to_acc not in accounts:
        return "One or both accounts not found!"
    
    if accounts[from_acc]["balance"] >= amount:
        accounts[from_acc]["balance"] -= amount
        accounts[to_acc]["balance"] += amount
        return f"Transferred {amount} from {accounts[from_acc]['name']} to {accounts[to_acc]['name']}."
    else:
        return "Insufficient funds!"

print(create_account("123", "Amos", overdraft_limit=100))
print(create_account("456", "Goddiya"))

print(deposit("123", 700))
print(withdraw("123", 300))
print(transfer("123", "456", 100))

# Batch deposits into multiple accounts at once
batch_deposit(("123", 50), ("456", 300))

