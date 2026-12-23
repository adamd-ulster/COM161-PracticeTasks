import pickle

def pickle_bank_data(bank_data, path):
    return pickle.dump(bank_data, open(path, 'wb'))

def unpickle_bank_data(dat_file):
    loaded = pickle.load(open(dat_file, 'rb'))
    print(f"Unpickled Bank Data: {loaded}")

def main():
    data = {}
    text_file = open(r'bank_accounts.txt', 'r')
    output_path = r'bank.dat'
    data = dict(line.strip().split(",") for line in text_file)
    print(f"\nOriginal data: {data}\n")
    pickle_bank_data(data, output_path)
    unpickle_bank_data(output_path)

main()