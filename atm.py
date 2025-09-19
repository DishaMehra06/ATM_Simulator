import mysql.connector

# Database connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",         # apna MySQL username
    password="yourpass", # apna MySQL password
    database="atm_db"
)
cursor = conn.cursor()

def check_balance(account_no):
    cursor.execute("SELECT balance FROM accounts WHERE account_no=%s", (account_no,))
    bal = cursor.fetchone()
    if bal:
        print(f"\n💰 Current Balance: ₹{bal[0]}\n")
    else:
        print("⚠️ Account not found!")

def deposit(account_no, amount):
    cursor.execute("UPDATE accounts SET balance = balance + %s WHERE account_no=%s", (amount, account_no))
    conn.commit()
    print(f"\n✅ ₹{amount} deposited successfully!\n")

def withdraw(account_no, amount):
    cursor.execute("SELECT balance FROM accounts WHERE account_no=%s", (account_no,))
    bal = cursor.fetchone()
    if bal and bal[0] >= amount:
        cursor.execute("UPDATE accounts SET balance = balance - %s WHERE account_no=%s", (amount, account_no))
        conn.commit()
        print(f"\n✅ ₹{amount} withdrawn successfully!\n")
    else:
        print("\n❌ Insufficient balance!\n")

def login(account_no, pin):
    cursor.execute("SELECT * FROM accounts WHERE account_no=%s AND pin=%s", (account_no, pin))
    return cursor.fetchone() is not None

def main():
    print("===== 💳 ATM SIMULATOR =====")
    acc = int(input("Enter Account Number: "))
    pin = int(input("Enter PIN: "))

    if not login(acc, pin):
        print("❌ Invalid Account or PIN!")
        return

    while True:
        print("\n1. Check Balance\n2. Deposit\n3. Withdraw\n4. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            check_balance(acc)
        elif choice == "2":
            amt = float(input("Enter amount to deposit: "))
            deposit(acc, amt)
        elif choice == "3":
            amt = float(input("Enter amount to withdraw: "))
            withdraw(acc, amt)
        elif choice == "4":
            print("👋 Thank you for using ATM Simulator!")
            break
        else:
            print("⚠️ Invalid choice!")

if __name__ == "__main__":
    main()
