from summarizer import summarize_text
from utils import (count_words, get_user_text, get_valid_choice, calculate_compression_ratio)

def main():
    print("""
========================================
          AI TEXT SUMMARIZER
========================================
""")

    while True:
        print("""
        1. Summarize Text
        2. Exit
        """)

        option = get_valid_choice(
            "choose an option: ",
            ["1","2"]
        )

        if option == "1":

            #get text from the user
            text = get_user_text()

            if not text:
                print("\n Please enter some text! ")
                continue

            #display summary length options
            print("""
Choose Summary Length:

1. Short
2. Medium
3. Detailed
""")

            length_choice = get_valid_choice(
                "choose summary length: ",
                ["1","2","3"]
            )

            length_options = {
                "1": "short",
                "2": "medium",
                "3": "detailed"
            }

            summary_length = length_options[length_choice]

              # Display summary format options
            print("""
Choose Summary Format:

1. Paragraph
2. Bullet Points
""")

            format_choice = get_valid_choice(
                "Choose summary format: ",
                ["1", "2"]
            )

            format_options = {
                "1": "paragraph",
                "2": "bullet"
            }

            summary_format = format_options[format_choice]

            print("\nGenerating your summary...")
            print("Please wait...\n")

            try:
                # Generate summary using Ollama
                summary = summarize_text(
                    text,
                    summary_length,
                    summary_format
                )

                # Display the result
                print("\n========================================")
                print("              SUMMARY")
                print("========================================\n")

                print(summary)

                # Calculate statistics
                original_words = count_words(text)
                summary_words = count_words(summary)

                compression = calculate_compression_ratio(
                    text,
                    summary
                )

                print("\n========================================")
                print("           SUMMARY STATISTICS")
                print("========================================")

                print(f"Original word count : {original_words}")
                print(f"Summary word count  : {summary_words}")
                print(f"Compression ratio   : {compression}%")

                print("\n========================================\n")

            except Exception as error:
                print("\nSomething went wrong while generating the summary.")
                print(f"Error: {error}")
                print("\nCheck that Ollama is running and the model is installed.")

        elif option == "2":

            print("\nThank you for using AI Text Summarizer!")
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
