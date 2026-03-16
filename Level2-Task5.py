def count_words_in_file(filename):
    # Initialize a dictionary to store word counts
    word_counts = {}

    try:
        with open(filename, 'r') as file:
            for line in file:
                # Remove punctuation and convert to lowercase
                words = line.translate(str.maketrans('', '', '.,;:"\'!?')).lower().split()
                for word in words:
                    if word in word_counts:
                        word_counts[word] += 1
                    else:
                        word_counts[word] = 1

        # Sort words in alphabetical order
        sorted_word_counts = sorted(word_counts.items())

        # Display the word counts
        for word, count in sorted_word_counts:
            print(f"{word}: {count}")

    except FileNotFoundError:
        print(f"File {filename} not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Replace 'yourfile.txt' with the path to your text file
count_words_in_file('Easy.txt')
