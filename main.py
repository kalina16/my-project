
# Final Mini Project
# Created by: kalkidan siyoum

import sys
from abc import ABC, abstractmethod
import heapq

def main():
    while True:
        print("\n" + "="*50)
        print("         MAIN MENU: ADDIS BANK ASSIGNMENTS")
        print("="*50)
        print("1. Project 1: Personal Finance Tracker (Day 2)")
        print("2. Project 2: Addis Bank Account System V1 (Day 4)")
        print("3. Project 3: Addis Bank System V2 (Day 5 - Inheritance)")
        print("4. Project 4: Clean Addis Bank System (SOLID + Design Patterns)")
        print("5. Project 5: Bank Customer Service Simulator (Data Structures)")
        print("6. Project 6: Bank Transaction Analyzer (Recursion/Search)")
        print("7. Project 7: Bank Network & Priority System (Trees/Graphs/Heaps)")
        print("8. Exit Program")
        print("="*50)
        
        choice = input("Select a project (1-8): ").strip()
        print("\n")
        
        if choice == '1':
            run_project_1()
        elif choice == '2':
            run_project_2()
        elif choice == '3':
            run_project_3()
        elif choice == '4':
            run_project_4()
        elif choice == '5':
            run_project_5()
        elif choice == '6':
            run_project_6()
        elif choice == '7':
            run_project_7()
        elif choice == '8':
            print("Exiting program. Goodbye!")
            sys.exit()
        else:
            print("Invalid choice. Please select a number between 1 and 8.")


# PROJECT 1: PERSONAL FINANCE TRACKER

def run_project_1():
    print("--- PROJECT 1: FINANCE TRACKER ---")
    balance = 0.0
    
    def add_income(amount):
        nonlocal balance
        balance += amount
        print(f"Income of ${amount:.2f} added. New balance: ${balance:.2f}")

    def add_expense(amount):
        nonlocal balance
        if amount > balance:
            print("Error: Insufficient balance!")
        else:
            balance -= amount
            print(f"Expense of ${amount:.2f} added. New balance: ${balance:.2f}")

    def show_balance():
        print(f"Current balance: ${balance:.2f}")

    while True:
        print("\nFinance Menu:")
        print("1. Add income")
        print("2. Add expense")
        print("3. Show balance")
        print("4. Exit")
        
        choice = input("Choose option: ").strip()
        if choice == '1':
            try:
                amt = float(input("Enter income amount: "))
                if amt <= 0: raise ValueError("Amount must be positive")
                add_income(amt)
            except ValueError as e:
                print(f"Invalid input: {e}")
        elif choice == '2':
            try:
                amt = float(input("Enter expense amount: "))
                if amt <= 0: raise ValueError("Amount must be positive")
                add_expense(amt)
            except ValueError as e:
                print(f"Invalid input: {e}")
        elif choice == '3':
            show_balance()
        elif choice == '4':
            print("Exiting Finance Tracker...")
            break
        else:
            print("Invalid selection.")


# PROJECT 2: ADDIS BANK V1 (ENCAPSULATION & DICT)

def run_project_2():
    print("--- PROJECT 2: ADDIS BANK V1 ---")
    
    class BankAccount:
        def __init__(self, acc_num, name, initial_balance=0):
            self._acc_num = acc_num
            self._name = name
            self._balance = initial_balance
            
        def deposit(self, amount):
            if amount > 0:
                self._balance += amount
                return True
            return False
            
        def withdraw(self, amount):
            if 0 < amount <= self._balance:
                self._balance -= amount
                return True
            return False
            
        def get_balance(self):
            return self._balance
            
        def get_info(self):
            return f"Acc#: {self._acc_num}, Name: {self._name}, Balance: ${self._balance:.2f}"
            
    accounts = {} # Dictionary: account_number -> BankAccount object
    
    def create_account():
        try:
            acc_num = input("Enter account number: ").strip()
            if acc_num in accounts:
                print("Error: Account number already exists!")
                return
            name = input("Enter account holder name: ").strip()
            bal = float(input("Enter initial balance: "))
            if bal < 0: raise ValueError("Balance cannot be negative")
            accounts[acc_num] = BankAccount(acc_num, name, bal)
            print("Account created successfully!")
        except ValueError as e:
            print(f"Error: {e}")

    def find_account():
        acc_num = input("Enter account number: ").strip()
        if acc_num in accounts:
            return accounts[acc_num]
        print("Account not found.")
        return None

    while True:
        print("\nAddis Bank V1 Menu:")
        print("1. Create new account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Check balance")
        print("5. View account info")
        print("6. Exit")
        
        choice = input("Choose option: ").strip()
        if choice == '1':
            create_account()
        elif choice in ('2', '3', '4', '5'):
            acc = find_account()
            if acc:
                if choice == '2':
                    try:
                        amt = float(input("Deposit amount: "))
                        if acc.deposit(amt): print("Deposit successful.")
                        else: print("Invalid amount.")
                    except ValueError: print("Invalid number.")
                elif choice == '3':
                    try:
                        amt = float(input("Withdraw amount: "))
                        if acc.withdraw(amt): print("Withdrawal successful.")
                        else: print("Insufficient funds or invalid amount.")
                    except ValueError: print("Invalid number.")
                elif choice == '4':
                    print(f"Current balance: ${acc.get_balance():.2f}")
                elif choice == '5':
                    print(acc.get_info())
        elif choice == '6':
            print("Exiting Bank V1...")
            break
        else:
            print("Invalid selection.")


# PROJECT 3: ADDIS BANK V2 (INHERITANCE & ABC)
# ====================================================
def run_project_3():
    print("--- PROJECT 3: ADDIS BANK V2 (INHERITANCE) ---")
    
    class Account(ABC):
        def __init__(self, acc_num, name, balance=0):
            self._acc_num = acc_num
            self._name = name
            self._balance = balance
            
        @abstractmethod
        def withdraw(self, amount):
            pass
            
        def deposit(self, amount):
            if amount > 0:
                self._balance += amount
                return True
            return False
            
        def get_balance(self):
            return self._balance
            
        def get_statement(self):
            return f"Acc: {self._acc_num}, Holder: {self._name}, Balance: ${self._balance:.2f}"

    class SavingsAccount(Account):
        def __init__(self, acc_num, name, balance=0, interest_rate=0.05):
            super().__init__(acc_num, name, balance)
            self.interest_rate = interest_rate
            
        def withdraw(self, amount):
            if 0 < amount <= self._balance:
                self._balance -= amount
                return True
            return False
            
        def apply_interest(self):
            self._balance += self._balance * self.interest_rate
            print(f"Interest applied. New balance: ${self._balance:.2f}")

    class CurrentAccount(Account):
        def __init__(self, acc_num, name, balance=0, overdraft_limit=500):
            super().__init__(acc_num, name, balance)
            self.overdraft_limit = overdraft_limit
            
        def withdraw(self, amount):
            if 0 < amount <= self._balance + self.overdraft_limit:
                self._balance -= amount
                return True
            return False

    class FixedDepositAccount(SavingsAccount):
        def __init__(self, acc_num, name, balance=0, term_years=1):
            super().__init__(acc_num, name, balance, interest_rate=0.08)
            self.term_years = term_years
            self.is_locked = True
            
        def withdraw(self, amount):
            if self.is_locked:
                print("Error: Cannot withdraw from Fixed Deposit before maturity!")
                return False
            return super().withdraw(amount)

    accounts = [] # List to hold all account objects

    while True:
        print("\nAddis Bank V2 Menu:")
        print("1. Create Savings Account")
        print("2. Create Current Account")
        print("3. Deposit")
        print("4. Withdraw")
        print("5. Show statement")
        print("6. Apply interest to all savings accounts")
        print("7. Show all accounts (Polymorphism)")
        print("8. Exit")
        
        choice = input("Choose option: ").strip()
        try:
            if choice == '1':
                num = input("Acc Num: ").strip()
                name = input("Name: ").strip()
                bal = float(input("Initial Balance: "))
                accounts.append(SavingsAccount(num, name, bal))
                print("Savings Account created.")
            elif choice == '2':
                num = input("Acc Num: ").strip()
                name = input("Name: ").strip()
                bal = float(input("Initial Balance: "))
                accounts.append(CurrentAccount(num, name, bal))
                print("Current Account created.")
            elif choice == '3':
                num = input("Acc Num: ").strip()
                for acc in accounts:
                    if acc._acc_num == num:
                        amt = float(input("Amount: "))
                        if acc.deposit(amt): print("Deposited.")
                        else: print("Invalid amount.")
                        break
                else: print("Account not found.")
            elif choice == '4':
                num = input("Acc Num: ").strip()
                for acc in accounts:
                    if acc._acc_num == num:
                        amt = float(input("Amount: "))
                        if acc.withdraw(amt): print("Withdrawn.")
                        else: print("Withdrawal failed (check limit/funds).")
                        break
                else: print("Account not found.")
            elif choice == '5':
                num = input("Acc Num: ").strip()
                for acc in accounts:
                    if acc._acc_num == num:
                        print(acc.get_statement())
                        break
                else: print("Account not found.")
            elif choice == '6':
                for acc in accounts:
                    if isinstance(acc, SavingsAccount):
                        acc.apply_interest()
            elif choice == '7':
                for acc in accounts:
                    print(acc.get_statement())
            elif choice == '8':
                break
            else:
                print("Invalid selection.")
        except ValueError:
            print("Invalid input type.")


# PROJECT 4: CLEAN ADDIS BANK (SOLID + DESIGN PATTERNS)

def run_project_4():
    print("--- PROJECT 4: CLEAN ADDIS BANK (SOLID) ---")
    
    # 1. Singleton Pattern (BankConfig)
    class BankConfig:
        _instance = None
        def __new__(cls):
            if cls._instance is None:
                cls._instance = super(BankConfig, cls).__new__(cls)
                cls._instance.interest_rate = 0.05
                cls._instance.overdraft_limit = 500
            return cls._instance

    # 2. Observer Pattern
    class Observer(ABC):
        @abstractmethod
        def update(self, account_num, amount):
            pass

    class SMSAlert(Observer):
        def update(self, account_num, amount):
            print(f"[SMS] Alert: Large withdrawal of ${amount:.2f} made on account {account_num}.")

    class AuditLog(Observer):
        def update(self, account_num, amount):
            print(f"[AUDIT] Log: Account {account_num} withdrew ${amount:.2f}. Logged to database.")

    class Subject(ABC):
        def __init__(self):
            self._observers = []
        def attach(self, observer):
            self._observers.append(observer)
        def detach(self, observer):
            self._observers.remove(observer)
        def notify(self, account_num, amount):
            for observer in self._observers:
                observer.update(account_num, amount)

    # 3. Abstraction (Liskov Substitution)
    class Account(ABC, Subject):
        def __init__(self, acc_num, name, balance=0):
            super().__init__()
            self._acc_num = acc_num
            self._name = name
            self._balance = balance
            
        @abstractmethod
        def withdraw(self, amount):
            pass
            
        def deposit(self, amount):
            if amount > 0:
                self._balance += amount
                
        def get_balance(self):
            return self._balance
            
        def get_info(self):
            return f"Acc: {self._acc_num}, Name: {self._name}, Bal: ${self._balance:.2f}"

    class SavingsAccount(Account):
        def withdraw(self, amount):
            if 0 < amount <= self._balance:
                self._balance -= amount
                if amount > 1000: # Large withdrawal threshold
                    self.notify(self._acc_num, amount)
                return True
            return False

    class CurrentAccount(Account):
        def __init__(self, acc_num, name, balance=0):
            super().__init__(acc_num, name, balance)
            self.overdraft = BankConfig().overdraft_limit
            
        def withdraw(self, amount):
            if 0 < amount <= self._balance + self.overdraft:
                self._balance -= amount
                if amount > 1000:
                    self.notify(self._acc_num, amount)
                return True
            return False

    # 4. Factory Pattern
    class AccountFactory:
        @staticmethod
        def create_account(acc_type, num, name, bal):
            if acc_type.lower() == 'savings':
                return SavingsAccount(num, name, bal)
            elif acc_type.lower() == 'current':
                return CurrentAccount(num, name, bal)
            else:
                raise ValueError("Unknown account type")

    # Setup
    accounts_db = {}
    sms = SMSAlert()
    audit = AuditLog()
    factory = AccountFactory()

    while True:
        print("\nClean Addis Bank (SOLID) Menu:")
        print("1. Create Account (Factory)")
        print("2. Deposit")
        print("3. Withdraw (triggers Observer for large amounts)")
        print("4. Show Balance")
        print("5. Apply Interest (without breaking code)")
        print("6. Exit")
        
        choice = input("Choose: ").strip()
        try:
            if choice == '1':
                a_type = input("Account type (Savings/Current): ").strip()
                num = input("Acc Num: ").strip()
                name = input("Name: ").strip()
                bal = float(input("Initial Bal: "))
                acc = factory.create_account(a_type, num, name, bal)
                acc.attach(sms)
                acc.attach(audit)
                accounts_db[num] = acc
                print(f"Created {a_type} account.")
            elif choice in ('2', '3', '4'):
                num = input("Acc Num: ").strip()
                if num in accounts_db:
                    acc = accounts_db[num]
                    if choice == '2':
                        amt = float(input("Amount: "))
                        acc.deposit(amt)
                        print("Deposited.")
                    elif choice == '3':
                        amt = float(input("Amount: "))
                        if acc.withdraw(amt): print("Withdrawn.")
                        else: print("Insufficient balance.")
                    elif choice == '4':
                        print(f"Balance: ${acc.get_balance():.2f}")
                else: print("Account not found.")
            elif choice == '5':
                rate = BankConfig().interest_rate
                for acc in accounts_db.values():
                    if isinstance(acc, SavingsAccount):
                        acc.deposit(acc.get_balance() * rate) # use deposit to apply interest
                print("Interest applied to savings accounts.")
            elif choice == '6': break
            else: print("Invalid option.")
        except ValueError as e:
            print(f"Error: {e}")


# PROJECT 5: CUSTOMER SERVICE SIMULATOR (STACK & DICT)

def run_project_5():
    print("--- PROJECT 5: CUSTOMER SERVICE SIMULATOR ---")
    
    customers = {} # Dictionary for O(1) lookup
    transaction_stack = [] # Stack for undo operations (list of tuples: (acc_num, amount, type))
    
    def make_transaction():
        acc_num = input("Enter account number: ").strip()
        if acc_num not in customers:
            customers[acc_num] = {"balance": 0, "history": []}
        
        t_type = input("Transaction type (deposit/withdraw): ").strip().lower()
        try:
            amt = float(input("Amount: "))
            if t_type == "withdraw" and customers[acc_num]["balance"] < amt:
                print("Insufficient balance!")
                return
                
            if t_type == "deposit":
                customers[acc_num]["balance"] += amt
            elif t_type == "withdraw":
                customers[acc_num]["balance"] -= amt
            else:
                print("Invalid transaction type.")
                return
                
            transaction_stack.append((acc_num, amt, t_type))
            print(f"Transaction processed. New balance: ${customers[acc_num]['balance']:.2f}")
        except ValueError:
            print("Invalid amount.")

    def undo_last_transaction():
        if not transaction_stack:
            print("No transactions to undo.")
            return
        acc_num, amt, t_type = transaction_stack.pop()
        # Reverse the transaction
        if t_type == "deposit":
            customers[acc_num]["balance"] -= amt
        elif t_type == "withdraw":
            customers[acc_num]["balance"] += amt
        print(f"Undone transaction for account {acc_num}. Updated balance: ${customers[acc_num]['balance']:.2f}")

    def search_customer():
        acc_num = input("Enter account number to search: ").strip()
        # O(1) lookup with dictionary
        if acc_num in customers:
            print(f"Found customer: {acc_num}, Balance: ${customers[acc_num]['balance']:.2f}")
        else:
            print("Customer not found.")

    while True:
        print("\nCustomer Service Menu:")
        print("1. Make a transaction (Push to history)")
        print("2. Undo last transaction (Pop)")
        print("3. Search customer by account number (Dict O(1))")
        print("4. Exit")
        
        choice = input("Choose: ").strip()
        if choice == '1':
            make_transaction()
        elif choice == '2':
            undo_last_transaction()
        elif choice == '3':
            search_customer()
        elif choice == '4':
            break
        else:
            print("Invalid selection.")


# PROJECT 6: TRANSACTION ANALYZER (RECURSION, SORT, SEARCH)

def run_project_6():
    print("--- PROJECT 6: TRANSACTION ANALYZER ---")
    
    transactions = [] # List of (amount, date, type) tuples
    
    def recursive_balance(tx_list, index=0):
        # Recursively calculate total balance
        if index == len(tx_list):
            return 0
        amt, _, t_type = tx_list[index]
        if t_type == 'deposit':
            return amt + recursive_balance(tx_list, index+1)
        else:
            return -amt + recursive_balance(tx_list, index+1)
            
    def recursive_report_threshold(tx_list, threshold, index=0, results=None):
        # Bonus: Recursively generate report for tx > threshold
        if results is None: results = []
        if index == len(tx_list):
            return results
        amt, date, _ = tx_list[index]
        if amt > threshold:
            results.append(f"${amt} on {date}")
        return recursive_report_threshold(tx_list, threshold, index+1, results)

    def binary_search(arr, target, low, high):
        if low > high:
            return -1
        mid = (low + high) // 2
        if arr[mid][0] == target:
            return mid
        elif arr[mid][0] < target:
            return binary_search(arr, target, mid+1, high)
        else:
            return binary_search(arr, target, low, mid-1)

    while True:
        print("\nTransaction Analyzer Menu:")
        print("1. Add transaction (amt, date, type)")
        print("2. Calculate total balance (Recursive)")
        print("3. Sort transactions (by amount)")
        print("4. Search unsorted (Linear O(n))")
        print("5. Search sorted (Binary O(log n))")
        print("6. Report high value transactions (Recursive bonus)")
        print("7. Exit")
        
        choice = input("Choose: ").strip()
        try:
            if choice == '1':
                amt = float(input("Amount: "))
                date = input("Date (YYYY-MM-DD): ").strip()
                t_type = input("Type (deposit/withdraw): ").strip().lower()
                if t_type not in ('deposit', 'withdraw'): raise ValueError("Invalid type")
                transactions.append((amt, date, t_type))
                print("Transaction added.")
            elif choice == '2':
                if not transactions: print("No transactions.")
                else: print(f"Recursive total balance: ${recursive_balance(transactions):.2f}")
            elif choice == '3':
                # Sorting by amount
                transactions.sort(key=lambda x: x[0])
                print("Transactions sorted by amount.")
                for t in transactions:
                    print(f"{t[2].capitalize()} ${t[0]:.2f} on {t[1]}")
            elif choice == '4':
                target = float(input("Search amount: "))
                idx = -1
                # Linear search O(n)
                for i, tx in enumerate(transactions):
                    if tx[0] == target:
                        idx = i; break
                if idx != -1: print(f"Found at index {idx}: {transactions[idx]}")
                else: print("Not found.")
            elif choice == '5':
                if not transactions: print("No data.")
                else:
                    if any(transactions[i][0] > transactions[i+1][0] for i in range(len(transactions)-1)):
                        print("Warning: Data unsorted. Binary search requires sorted data. Run Sort first.")
                    else:
                        target = float(input("Search amount: "))
                        idx = binary_search(transactions, target, 0, len(transactions)-1)
                        if idx != -1: print(f"Found at index {idx}: {transactions[idx]}")
                        else: print("Not found.")
            elif choice == '6':
                threshold = float(input("Threshold amount: "))
                results = recursive_report_threshold(transactions, threshold)
                if results:
                    print("Transactions above threshold:")
                    for r in results: print(r)
                else: print("None found.")
            elif choice == '7':
                break
            else:
                print("Invalid selection.")
        except (ValueError, IndexError) as e:
            print(f"Error: {e}")


# PROJECT 7: BANK NETWORK & PRIORITY SYSTEM (TREE, GRAPH, HEAP)

def run_project_7():
    print("--- PROJECT 7: NETWORK & PRIORITY SYSTEM ---")
    
    # 1. TREE for Branch Hierarchy
    class OrgNode:
        def __init__(self, name, role="Employee"):
            self.name = name
            self.role = role
            self.children = []
            
        def add_child(self, child_node):
            self.children.append(child_node)
            
        def display(self, level=0):
            indent = " " * (level * 4)
            print(f"{indent}- {self.name} ({self.role})")
            for child in self.children:
                child.display(level + 1)

    # 2. BST for Search Bonus
    class BSTNode:
        def __init__(self, acc_num, name):
            self.acc_num = acc_num
            self.name = name
            self.left = None
            self.right = None
            
    class BinarySearchTree:
        def __init__(self):
            self.root = None
            
        def insert(self, acc_num, name):
            if self.root is None:
                self.root = BSTNode(acc_num, name)
                return
            current = self.root
            while True:
                if acc_num < current.acc_num:
                    if current.left is None:
                        current.left = BSTNode(acc_num, name); break
                    current = current.left
                else:
                    if current.right is None:
                        current.right = BSTNode(acc_num, name); break
                    current = current.right
                    
        def search(self, acc_num):
            current = self.root
            while current:
                if acc_num == current.acc_num:
                    return current
                elif acc_num < current.acc_num:
                    current = current.left
                else:
                    current = current.right
            return None

    # 3. GRAPH for Transfer Network (Adjacency List)
    class TransferGraph:
        def __init__(self):
            self.adjacency = {} # dict {account: [connected_accounts]}
            
        def add_connection(self, acc1, acc2):
            if acc1 not in self.adjacency: self.adjacency[acc1] = []
            if acc2 not in self.adjacency: self.adjacency[acc2] = []
            self.adjacency[acc1].append(acc2)
            self.adjacency[acc2].append(acc1)
            
        def bfs_display(self, start_acc):
            if start_acc not in self.adjacency:
                print("Customer not in network.")
                return
            visited = set()
            queue = [start_acc]
            visited.add(start_acc)
            print(f"BFS/DFS Connections from {start_acc}:")
            while queue:
                acc = queue.pop(0) # BFS
                print(f" - {acc}", end=" ")
                for neighbor in self.adjacency[acc]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append(neighbor)
            print()

    # 4. HEAP for Urgent Transactions
    class PriorityHeap:
        def __init__(self):
            self.heap = [] # (priority, id, description)
            self.counter = 0
            
        def add_urgent(self, priority, desc):
            # max-heap simulation: use negative priority
            heapq.heappush(self.heap, (-priority, self.counter, desc))
            self.counter += 1
            
        def process_highest(self):
            if not self.heap: return None
            _, _, desc = heapq.heappop(self.heap)
            return desc

    # Setup
    root_node = OrgNode("Head Office", "HQ")
    bst = BinarySearchTree()
    graph = TransferGraph()
    heap = PriorityHeap()

    while True:
        print("\nNetwork & Priority Menu:")
        print("1. Add new branch/employee (Tree)")
        print("2. Add money transfer connection (Graph)")
        print("3. Show connected customers (Graph BFS/DFS)")
        print("4. Add urgent transaction (Heap)")
        print("5. Process highest priority transaction (Heap)")
        print("6. Search customer account in BST")
        print("7. Exit")
        
        choice = input("Choose: ").strip()
        try:
            if choice == '1':
                parent = input("Parent branch/employee name: ").strip()
                new_node = input("New employee name: ").strip()
                role = input("Role: ").strip()
                # Find parent (simplified recursive search for demo)
                def find_node(node, target_name):
                    if node.name == target_name: return node
                    for child in node.children:
                        result = find_node(child, target_name)
                        if result: return result
                    return None
                parent_node = find_node(root_node, parent)
                if parent_node:
                    parent_node.add_child(OrgNode(new_node, role))
                    print("Employee added to tree.")
                else:
                    print("Parent not found. Adding as new root child.")
                    root_node.add_child(OrgNode(new_node, role))
                
                print("\nCurrent Hierarchy:")
                root_node.display()
            elif choice == '2':
                acc1 = input("Account A: ").strip()
                acc2 = input("Account B: ").strip()
                graph.add_connection(acc1, acc2)
                print("Connection added.")
            elif choice == '3':
                acc = input("Start customer account: ").strip()
                graph.bfs_display(acc)
            elif choice == '4':
                p = int(input("Priority (higher number = more urgent): "))
                desc = input("Transaction description: ").strip()
                heap.add_urgent(p, desc)
                print("Urgent transaction queued.")
            elif choice == '5':
                desc = heap.process_highest()
                if desc: print(f"Processing: {desc}")
                else: print("No urgent transactions.")
            elif choice == '6':
                # We didn't add customers to BST automatically, so let's add one if not found
                acc = input("Search account number: ").strip()
                # Create dummy accounts if not exists
                if bst.search(acc) is None:
                    name = input(f"Account {acc} not found in BST. Enter customer name to add: ").strip()
                    bst.insert(acc, name)
                    print("Added to BST.")
                else:
                    node = bst.search(acc)
                    print(f"Found Customer: {node.name} (Account: {node.acc_num})")
            elif choice == '7':
                break
            else:
                print("Invalid selection.")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()