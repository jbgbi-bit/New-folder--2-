Name=input("Enter the name of the account holder: ")
Balance=float(input("Enter the initial balance: "))

account={
    "name": Name,
    "balance": Balance
}
Account_type=("savings", "current")
print("available account types: ", Account_type)


type=input("Enter the type of account (savings/current): ")

transaction =[]
operation = input("Enter operation (deposit / withdraw): ")

if operation == "deposit":
    amount = float(input("Enter amount to deposit: "))
    account["balance"] += amount
    transaction.append(amount)
    print("Deposit Successful!")

elif operation == "withdraw":
    amount = float(input("Enter amount to withdraw: "))
    
    if amount <= account["balance"]:
        account["balance"] -= amount
        transaction.append(-amount) 
        print("Withdrawal Successful!")
    else:
        print("Insufficient Balance")
else:
    print("Invalid operation")

print("___Bank Summary___") 
print("Account Holder: ", account["name"])
print("Account Type: ", type)
print("Final Balance: ", account["balance"])
print("All Transactions: ", transaction)

        