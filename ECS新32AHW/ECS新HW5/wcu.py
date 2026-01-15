#wcu.py
#Victor Zhang
#
#reads one or more text files specified by the user, calculates the total number of words,the number of lines, the number of characters, and importantly, the number of unique words in the text
import sys
import string
#read file
def read_file(filename):
    """
    Reads the content of the file specified by filename.
    This function includes error handling for file operations.
    """
    lines = []  #initialize list to hold lines in the file
    try:
        with open(filename, 'r') as file:
            lines =file.readlines()
    except FileNotFoundError:
        print("fial")

    return lines
#process line to get information and counts
def process_lines(lines):
    """
    Processes the lines from the file.
    Counts lines, words, characters, and unique words.
    """
    #length of lines
    line_count = len(lines)
    #sum together
    word_count=sum(len(line.split())for line in lines)
    #samiliar with word count
    char_count= sum(len(line)for line in lines)
    unique_words = {}
    #out in lowercase to help us find unqiue word
    for line in lines:
        words =line.lower().split()
        for word in words :
            unique_words[word]=unique_words.get(word, 0)+1 

    return line_count, word_count, char_count, unique_words
#print the result
def display_results(filename, line_count, word_count, char_count, unique_word_count):
    """
    Displays the counting results.
    """
    print(f"Results for {filename}:")
    print(f"Lines: {line_count}")
    print(f"Words: {word_count}")
    print(f"Characters: {char_count}")
    print(f"Unique Words: {unique_word_count}")
#search unique word in word and show the result
def show_unique_words(unique_words):
    """
    This prints the list of unique words and their counts in descending order.
    """
    sorted_words = sorted(unique_words.items(), key=lambda x: x[1], reverse=True)
    for word, count in sorted_words:
        print(f"{count}	{word}")
#process whole file and print all result with using previous information
def process_file(filename, sort_unique_words=False):
    """
    Orchestrates the file processing by calling the functions defined above.
    """
    lines = read_file(filename)
    if lines:  # Check if the file was successfully read (non-empty list)
        line_count, word_count, char_count, unique_words = process_lines(lines)
        display_results(filename, line_count, word_count, char_count, len(unique_words))
        if sort_unique_words:
            print("\nCounts for each word\n--------------------")                                         
            show_unique_words(unique_words)
#main part for code to get result depends on sys.agrv
def main():
    """
    The main entry point of the program.
    Processes each filename provided as command-line arguments.
    """
    if len(sys.argv) < 2:
        print("Usage: python wcu.py <file1> [file2 ...] [-s/--sort]")
    else:
        sort_unique_words = False
        files = []

        #check if the --sort or -s is present
        if "--sort" in sys.argv or "-s" in sys.argv:
            sort_unique_words = True
            # Check if there only one file provided when sorting is enable
            if len(sys.argv) != 3:
                print("Usage: python wcu.py <file1> [file2 ...] [-s || --sort]")
                return
            files.append(sys.argv[1])
        else:
            #tract filenames from command line arguments
            files.extend(sys.argv[1:])

        for file in files:
            process_file(file, sort_unique_words)

if __name__ == "__main__":
    main()
