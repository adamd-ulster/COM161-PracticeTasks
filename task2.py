from pathlib import Path

def write_to_file():
    pass

def read_from_file(file):
    eye_colours = []
    with open(file, "r") as f:
        for line in f:
            if line.strip():
                colour, age = line.split(",", 1)
                eye_colours.append((colour.strip(), int(age.strip())))
    return eye_colours

def average_age(eye_colours):
    if not eye_colours:
        raise ValueError("No eye-colour records found")
    total_age = sum(age for colour, age in eye_colours)
    return total_age / len(eye_colours)

def percentage_colour(eye_colours):
    if not eye_colours:
        raise ValueError("No eye-colour records found")
    colours_count = {"Brown": 0, "Blue": 0, "Green": 0, "Hazel": 0}
    for colour, age in eye_colours:
        if colour in colours_count:
            colours_count[colour] += 1
    percentages = {}
    for colour, count in colours_count.items():
        percentage = count / len(eye_colours) * 100
        percentages[colour] = percentage
        print(f"Percentage for {colour}: {percentage:.1f}%")
    return percentages

def main():
    file_path = Path(__file__).with_name("optometry.txt")
    eye_colours_from_file = read_from_file(file_path)
    average = average_age(eye_colours_from_file)
    print(f"Average age: {average:.1f}")
    percentage_colour(eye_colours_from_file)

if __name__ == "__main__":
    main()