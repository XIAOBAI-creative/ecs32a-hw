#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# Gutentberg text analysis script template. 
#
# Modify this script to support your final report. 
#
# Author : Victor Zhang
#
import sys
import csv
from sentiment_analyzer import SentimentAnalyzer
import matplotlib.pyplot as plt

#``````````````````````````````````````````````````````````````````````````````````
# Here are some starter words for your analysis. It's not necessary to use anything
# other than these for your project. However, if during your exploration you realize
# that the inclusion of additional words will make a difference, then you encouraged
# to adapt these lists to your needs. 
#
starter_positive_words = [ #positive words for sentiment analysis
    "happy", "joy", "delight", "love", "wonderful", "fantastic",
    "brilliant", "amazing", "excellent", "success", "pleasure", 
    "positive", "thrilling", "delightful", "excellent", "marvelous",
    "splendid", "glad", "praise" , "admired", "joyful", "excited",
    "satisfactory","lively","ecstatic","precious", "glorious",
    "jubilant","captivating"
]

starter_negative_words = [#negative words for sentiment analysis
    "sad", "anger", "disappoint", "hate", "terrible", "awful",
    "horrible", "worse", "worst", "negative", "failure", "bad",
    "depressed", "poor", "fail", "dreadful","worried","dejected",
    "tormented","miserable", "terrible","unhappy", "dreadful",
    "painful", "unfortunate", "pitiful", "melancholic",
    "dreary","crestfallen", "desperate", "miserable","forsaken",
    "sullen","dismal", "sorrowful", "hopeless", "uneasy", "heavy"
]

starter_negation_words = [#negative words for behind words sentiment analysis
    "not", "never", "no", "nothing", "nowhere", "none",
    "cannot", "can't", "don't", "isn't", "aren't", "wasn't"
]

starter_intensifiers = [#intensifiers words for sentiment analysis
    "very", "extremely", "incredibly", "absolutely", "completely",
    "utterly", "highly", "totally", "exceptionally", "especially", 
    "extraordinarily", "most"
]

starter_downtoners = [#downtoners words for sentiment analysis
    "slightly", "somewhat", "a bit", "barely", "hardly", "just", 
    "less", "little", "marginally", "rarely", "scarcely", "sparsely"
]


#``````````````````````````````````````````````````````````````````````````````````
# You can use this function to extract all of the boiler plate that surrounds
# the text in downloaded text files.
#
def extract_gutenberg_text(lines):
    start_phrase = "*** START OF THE PROJECT GUTENBERG EBOOK"
    end_phrase = "*** END OF THE PROJECT GUTENBERG EBOOK"
    start_index = None
    end_index = None

    # Find the start and end indexes
    for i, line in enumerate(lines):
        if line.strip().startswith(start_phrase):
            start_index = i + 1  # Start after the line with the start phrase
        elif line.strip().startswith(end_phrase):
            end_index = i  # End before the line with the end phrase
            break

    # Extract and return the lines between start and end indexes
    if start_index is not None and end_index is not None:
        return lines[start_index:end_index]
    else:
        # Return an empty list if the start or end phrases are not found
        return []

#``````````````````````````````````````````````````````````````````````````````````
# You can use this function as a processor for some texts that have clear
# chapter bounderies deliniated by the word CHAPTER in all uppercase. 
# Note that with any kind of simple extraction like this, there may be
# problems that impact accuracy. 
#
def extract_chapters_from_gutenberg_lines(lines, epilogue="Epilogue"):
    chapters = {}
    current_chapter = ""
    chapter_lines = []
    in_chapter = False

    for line in lines:
        # Check for chapter start
        if line.strip().startswith("CHAPTER") or line.strip() == epilogue:
            # Save the previous chapter if it exists
            if in_chapter and current_chapter:
                chapters[current_chapter] = chapter_lines
                chapter_lines = []
            current_chapter = line.strip()
            in_chapter = True
        elif in_chapter:
            chapter_lines.append(line)

    # Add the last chapter if it exists
    if in_chapter and current_chapter:
        chapters[current_chapter] = chapter_lines

    return chapters

#``````````````````````````````````````````````````````````````````````````````````
# If you need to manually tag a file to break into chapters, as described in the 
# prompt, then you may find this function helpful. By default it assumes that
# you have tagged each chapter with [[[Chapter]]], but you can use a different
# tag if you pass it in as the second parameter.
#
def process_chapters_with_tag(lines_list, tag = "[[[Chapter]]]"):
    """
    Process the list of lines from a text, identifying chapters marked by a specific tag.
    Each chapter's title is considered to be the remaining text on the line containing the tag,
    with leading and trailing whitespace stripped.

    :param lines_list: List of lines from the text.
    :return: A dictionary with chapter titles as keys and the lines of each chapter as values.
    """
    chapters = {}
    current_chapter_title = None
    current_chapter_lines = []

    for line in lines_list:
        if "[[[CHAPTER]]]" in line:
            # If there's an ongoing chapter, save it
            if current_chapter_title:
                chapters[current_chapter_title] = current_chapter_lines
                current_chapter_lines = []

            # Update the current chapter title, removing the tag and leading/trailing spaces
            current_chapter_title = line.replace(tag, "").strip()
        else:
            # Add line to the current chapter
            if current_chapter_title:
                current_chapter_lines.append(line)

    # Don't forget to add the last chapter
    if current_chapter_title:
        chapters[current_chapter_title] = current_chapter_lines

    return chapters

#``````````````````````````````````````````````````````````````````````````````````
# You can use this function as a processor for texts that do not have clear
# chapter bounderies. It will give you an equal division of lines based
# on the number of lines_per_chater that you pass in. 
#  
# Note that with any kind of simple extraction like this, there may be
# problems that impact accuracy. 
#
def create_fake_chapters(lines, lines_per_chapter):
    """
    This function takes a list of lines from a text and divides it into fake chapters based on a specified number of lines per chapter.
    Each chapter is given a sequential title (Chapter 1, Chapter 2, etc.), and the lines are distributed accordingly.

    :param lines: List of text lines to be divided into chapters
    :param lines_per_chapter: Number of lines each chapter should contain
    :return: A dictionary with chapter titles as keys and lists of lines as values
    """
    chapters = {}
    chapter_count = 1
    for i in range(0, len(lines), lines_per_chapter):
        chapter_title = f"Chapter {chapter_count}"
        chapters[chapter_title] = lines[i:i + lines_per_chapter]
        chapter_count += 1
    return chapters

#``````````````````````````````````````````````````````````````````````````````````
# this will plot sentiment for one set of scores. Set the xlabel to whatever the
# index represents. 
# set up inital settings of graph
def plot_sentiment(numeric_scores, xlabel="Sentence Index"):
    plt.figure(figsize=(10, 6))
    plt.plot(numeric_scores, marker='o', linestyle='-', color='blue')
    plt.title('Sentiment Trend Over Sentences')
    plt.xlabel(xlabel)
    plt.ylabel('Sentiment Score')
    plt.grid(True)
    plt.show()

#``````````````````````````````````````````````````````````````````````````````````
# This function will plot sentiment for two sets of scores. Set the xlabel to 
# whatever the index represents. Note that to get some level of allignment between 
# the plots, the number of indices of both plots should be very similar, preferably 
# identical.
# two part of plot
def plot_dual_sentiment(results1, results2, label1='First Analysis', label2='Second Analysis', xlabel="Sentence Index"):
    plt.figure(figsize=(10, 6))
    
    # Assuming 'results1' and 'results2' are the lists of numeric scores to plot
    plt.plot(results1, marker='o', linestyle='-', color='blue', label=label1)
    plt.plot(results2, marker='o', linestyle='-', color='red', label=label2)
    
    plt.title('Sentiment Trend Comparison')
    plt.xlabel(xlabel)
    plt.ylabel('Sentiment Score')
    plt.legend()
    plt.grid(True)
    plt.show()


#``````````````````````````````````````````````````````````````````````````````````
# Use this function to compute the moving average of a list of values. The window
# size defaults to something that should give you reasonably smooth but useful 
# plots. Feel free to pass in a different window size. 
# draw the graph
def moving_average(values, window_size=20):
    """Calculate the moving average of a list of values given a window size."""
    averages = []
    for i in range(len(values)):
        if i+1 < window_size:
            # Not enough data points to calculate the average, append None or keep as is
            averages.append(None)
        else:
            # Calculate the moving average
            averages.append(sum(values[i-window_size+1:i+1]) / window_size)
    return averages
    

#``````````````````````````````````````````````````````````````````````````````````
# This is the main script for this analyzer. It conains a function that runs the 
# basic process over a single text showing the sentiment arc using two methods
# for extracting chapters. Use this as a guide to writing a script for performing
# your own analysis.
# main part of the code
def main():

    if len(sys.argv) < 2:
        print("Usage: python final_project.py <path_to_file>")
        sys.exit(1)
    
    analyzer = SentimentAnalyzer(starter_positive_words, starter_negative_words, starter_negation_words, starter_intensifiers, starter_downtoners)

    file = open(sys.argv[1], encoding = 'UTF-8')
    lines = file.readlines();
    file.close

    glines = extract_gutenberg_text(lines)

        
    # Using the extract_chapters_from_gutenberg method using a simple approach
    # Note that this is reasonably successful on pg1342.txt 
    # 
    # https://gutenberg.org/ebooks/1342
    #
    gutlines = extract_chapters_from_gutenberg_lines(glines)
    gutresults = [analyzer.analyze_sentiment(text, True, True)['overall_sentiment']['score'] for text in gutlines.values()]

    # integer division to approximate the lines per chapter by looking at the number
    # of chapters extracted by the gutenberg chapter method
    #
    lines_per_chapter = len(glines) // len(gutresults)

    # Create fake chapters with some number of lines per chapter
    #
    fakelines = create_fake_chapters(glines,lines_per_chapter)
    fakeresults = [analyzer.analyze_sentiment(text, True, True)['overall_sentiment']['score'] for text in fakelines.values()]

    lbl1 = "Chapters from Gutenberg"
    lbl2 = f"Chapters with {lines_per_chapter} lines per chapter"

    # plot both sentiment values using the same plot window
    #
    ma1 = moving_average(gutresults)
    ma2 = moving_average(fakeresults)

    plot_dual_sentiment(ma1, ma2,lbl1 ,lbl2, "Chapter Index")
        
if __name__ == "__main__":
    main()
