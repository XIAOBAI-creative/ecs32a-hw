import sys
import csv
from sentiment_analyzer import SentimentAnalyzer
import matplotlib.pyplot as plt

# Define starter word lists
starter_positive_words = [
    "happy", "joy", "delight", "love", "wonderful", "fantastic",
    "brilliant", "amazing", "excellent", "success", "pleasure",
    "positive"
]
starter_negative_words = [
    "sad", "anger", "disappoint", "hate", "terrible", "awful",
    "horrible", "worse", "worst", "negative", "failure", "bad"
]
starter_negation_words = [
    "not", "never", "no", "nothing", "nowhere", "none",
    "cannot", "can't", "don't", "isn't", "aren't", "wasn't"
]
starter_intensifiers = [
    "very", "extremely", "incredibly", "absolutely", "completely",
    "utterly", "highly", "totally", "exceptionally", "especially",
    "extraordinarily", "most"
]
starter_downtoners = [
    "slightly", "somewhat", "a bit", "barely", "hardly", "just",
    "less", "little", "marginally", "rarely", "scarcely", "sparsely"
]

def extract_gutenberg_text(lines):
    start_phrase = "*** START OF THE PROJECT GUTENBERG EBOOK"
    end_phrase = "*** END OF THE PROJECT GUTENBERG EBOOK"
    start_index = None
    end_index = None
    
    for i, line in enumerate(lines):
        if line.strip().startswith(start_phrase):
            start_index = i + 1 
        elif line.strip().startswith(end_phrase):
            end_index = i  
            break 
    
    if start_index is not None and end_index is not None:
        return lines[start_index:end_index]
    else:
        return []

def extract_chapters_from_gutenberg_lines(lines, epilogue="Epilogue"):
    chapters = {}
    current_chapter = ""
    chapter_lines = []
    in_chapter = False

    for line in lines:
        if line.strip().startswith("CHAPTER") or line.strip() == epilogue:
            if in_chapter and current_chapter:
                chapters[current_chapter] = chapter_lines
                chapter_lines = []
            current_chapter = line.strip()
            in_chapter = True
        elif in_chapter:
            chapter_lines.append(line)

    if in_chapter and current_chapter:
        chapters[current_chapter] = chapter_lines
    return chapters

def process_chapters_with_tag(lines_list, tag="[[[Chapter]]]"):
    
    chapters = {}
    current_chapter_title = None
    current_chapter_lines = []

    for line in lines_list:
        if "[[[CHAPTER]]]" in line:
            if current_chapter_title:
                chapters[current_chapter_title] = current_chapter_lines
                current_chapter_lines = []
            
            current_chapter_title = line.replace(tag, "").strip()
        else:
            if current_chapter_title:
                current_chapter_lines.append(line)
    
    if current_chapter_title:
        chapters[current_chapter_title] = current_chapter_lines
    
    return chapters

def create_fake_chapters(lines, lines_per_chapter):
    chapters = {}
    chapter_count = 1

    for i in range(0, len(lines), lines_per_chapter):
        chapter_title = f"Chapter {chapter_count}"
        chapters[chapter_title] = lines[i:i + lines_per_chapter]
        chapter_count += 1
    
    return chapters

def plot_sentiment(numeric_scores, xlabel="Sentence Index"):
    plt.figure(figsize=(10, 6))
    plt.plot(numeric_scores, marker='o', linestyle='-', color='blue')
    plt.title('Sentiment Trend Over Sentences')
    plt.xlabel(xlabel)
    plt.ylabel('Sentiment Score')
    plt.grid(True)
    plt.show()

def plot_dual_sentiment(results1, results2, label1='First Analysis', label2='Second Analysis', xlabel="Sentence Index"):
    plt.figure(figsize=(10, 6))
    plt.plot(results1, marker='o', linestyle='-', color='blue', label=label1)
    plt.plot(results2, marker='o', linestyle='-', color='red', label=label2)
    plt.title('Sentiment Trend Comparison')
    plt.xlabel(xlabel)
    plt.ylabel('Sentiment Score')
    plt.legend()
    plt.grid(True)
    plt.show()

def moving_average(values, window_size=20):
    averages = []
    for i in range(len(values)):
        if i+1 < window_size:
            averages.append(None)
        else:
            averages.append(sum(values[i-window_size+1:i+1]) / window_size)
    return averages

def main():
    if len(sys.argv)<2:
        print("Usage: python final_project.py <path_to_file>")
        sys.exit(1)
    analyzer = SentimentAnalyzer(starter_positive_words, starter_negative_words, starter_negation_words, starter_intensifiers, starter_downtoners)
    file = open(sys.argv[1], "r")
    lines = file.readlines()
    file.close

    glines = extract_gutenberg_text(lines)

    gutlines = extract_chapters_from_gutenberg_lines(glines)
    gutresults = [analyzer.analyze_sentiment(text, True, True)['overall_sentiment']['score'] for text in gutlines.values()]
    lines_per_chapter = len(glines) // len(gutresults)
    fakelines = create_fake_chapters(glines, lines_per_chapter)
    fakeresults = [analyzer.analyze_sentiment(text, True, True)['overall_sentiment']['score'] for text in fakelines.values()]
    ma1 = moving_average(gutresults)
    ma2 = moving_average(fakeresults)
    lbl1 = "Chapters from Gutenberg"
    lbl2 = f"Chapters with {lines_per_chapter} lines per chapter"
    plot_dual_sentiment(ma1, ma2,lbl1 ,lbl2, "Chapter Index")
if __name__ == "__main__":
    main()


