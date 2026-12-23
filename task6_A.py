def make_acc_list(text_file):
    accounts = []
    for line in text_file:
        acc, money = line.strip().split(',')
        accounts.append((acc, money))
    print(f"\nACCOUNT LIST: \n{accounts}")
    return accounts

def search_for_account(account_no, account_list):
    return any(account[0] == account_no for account in account_list)

def main():
    text_file = open(r'bank_accounts.txt', 'r')
    acc_list = make_acc_list(text_file)
    account = input(f"Enter an account number: ")
    if search_for_account(account, acc_list):
        print(f"Account {account} found.")
    else:
        print(f"Account {account} not found.")

main()