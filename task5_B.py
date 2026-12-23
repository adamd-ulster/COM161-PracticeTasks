text_file = open("/Users/adam/Documents/COM161 Intro to Programming/PracticeTasks/words.txt", "r")

def unique_word_finder(filename):
    full_list = []
    unique_list = []
    for line in filename:
        full_list.append(line.strip())
        if line.strip().lower() not in unique_list:
            unique_list.append(line.strip().lower())
    print(f"Full list: {full_list}")
    print(f"Unique list: {unique_list}")
    print(f"Number of unique words: {len(unique_list)}")

def letter_tally(words, letter):
    pass

unique_word_finder(text_file)