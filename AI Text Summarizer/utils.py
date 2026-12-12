def count_words(text):
    """return the no. of words in a text"""
    return len(text.split())

"""
count_words()	- Counts words in text
calculate_compression_ratio()	- Calculates how much shorter the summary is
get_valid_choice()	- Keeps asking until the user enters a valid choice
get_user_text()	- Takes multiple lines of text from the user

"""
def calculate_compression_ratio(original_text , summary_text):
    """Calculate how much shorter the summary is."""

    original_words = count_words(original_text)
    summary_words = count_words(summary_text)

    if original_words == 0:
        return 0

    ratio = (1 - summary_words / original_words) * 100

    return round(ratio,2)

def get_valid_choice(message, valid_choices):
    """Keep asking until the user enters a valid choice."""

    while True:
        choice = input(message).strip().lower()

        if choice in valid_choices:
            return choice
        print("invalid choice try AGAIN")

def get_user_text():
    """READ multiple lines until the user enters a blank line"""

    print("\n Enter your text below")
    print("press enter on an empty line when you finish: \n")

    lines = []

    while True:
        line = input()

        if not line.strip():
            break

        lines.append(line)

    return "\n".join(lines).strip()