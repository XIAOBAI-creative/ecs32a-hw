#sensentiment.py
#Victor Zhang
#
#split the input into sentences and analyze each sentences to get result and output file

import sys
import csv
#read file
def read_sentences(file_path):
    """
    Reads sentences from a given file and returns them as a list.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            #read file 
            file_content = file.read()
            #remove empty line
            file_content = '\n'.join([line.strip() for line in file_content.split('\n') if line.strip()])
            #put lines as string
            combined_lines = ' '.join(file_content.split('\n'))
            sentences = []#Split the content
            sentence = ''
            abbreviations = ['Dr. ', 'Mr. ', 'Mrs. ', 'Ms. ', 'Sr. ', 'Jr. ', 'etc. ']
            for word in combined_lines.split():
                sentence += word + ' '
                if word.endswith(('.', '!', '?')) and not any(sentence.endswith(abbreviation) for abbreviation in abbreviations):
                    sentences.append(sentence.strip())
                    sentence = ''
            # add sentence
            if sentence.strip():
                sentences.append(sentence.strip())
        return sentences
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        sys.exit(1)
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(1)
#get scores
def analyze_sentiment(sentences, positive_keywords, negative_keywords):
    """
    Analyzes the sentiment of each sentence based on given keywords.
    Returns counts of sentiments, detailed results, and overall sentiment.
    """
    sentiment_counts = {'positive': 0, 'negative': 0, 'neutral': 0}
    detailed_results = []
    total_score = 0
    non_neutral_count = 0

    for sentence in sentences:
        # Convert to lowercase for insensitive
        sentence_lower = sentence.lower()
        
        # Count positive, negative keywords
        positive_count = sum(sentence_lower.count(keyword) for keyword in positive_keywords)
        negative_count = sum(sentence_lower.count(keyword) for keyword in negative_keywords)

        # Determine result
        if positive_count > negative_count:
            sentiment = 'positive'
            total_score += 1
        elif negative_count > positive_count:
            sentiment = 'negative'
            total_score -= 1
        else:
            sentiment = 'neutral'

        # calculate counts and results
        sentiment_counts[sentiment] += 1
        detailed_results.append((sentiment, sentence.strip()))

        if sentiment != 'neutral':
            non_neutral_count += 1

    #calculate sentiments
    if non_neutral_count != 0:
        overall_sentiment = 'positive' if total_score > 0 else 'negative' if total_score < 0 else 'neutral'
    else:
        overall_sentiment = 'neutral'

    return sentiment_counts, detailed_results, overall_sentiment
#write out
def write_to_csv(detailed_results, output_file_name):
    """
    Writes the detailed sentiment analysis results to a CSV file.
    """
    try:
        with open(output_file_name, 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['Sentiment', 'Sentence'])
            for result in detailed_results:
                writer.writerow(result)
            Flage = True
    except Exception as e:
        print(f"Error writing to CSV file: {e}")
        Flage = False
    return Flage
    
#main part of the code to check sys.argv
def main():
    if len(sys.argv) != 2 and len(sys.argv) != 3:
        print("Usage: python sentiment.py <path_to_file> [csv_file_path]")
        sys.exit(1)
    #depends on sys.argy to output file or just a input result
    input_file = sys.argv[1]
    if len(sys.argv) == 3:
        output_file = sys.argv[2]
    else:
        output_file = None

    # Define keywords
    default_positive_keywords = ['good', 'great', 'excellent', 'positive', 'fortunate', 'correct', 'superior']
    default_negative_keywords = ['bad', 'terrible', 'poor', 'negative', 'unfortunate', 'wrong', 'inferior']
    
    sentences = read_sentences(input_file)
    sentiment_counts, detailed_results, _ = analyze_sentiment(sentences, default_positive_keywords, default_negative_keywords)

    total_score = sum(1 if sentiment == 'positive' else -1 if sentiment == 'negative' else 0 for sentiment, _ in detailed_results)
    non_neutral_count = sentiment_counts['positive'] + sentiment_counts['negative']

    if non_neutral_count != 0:
        overall_sentiment_score = total_score / non_neutral_count
    else:
        overall_sentiment_score = 0

    print(f"Positive: {sentiment_counts['positive']}")
    print(f"Negative: {sentiment_counts['negative']}")
    print(f"Neutral: {sentiment_counts['neutral']}")
    print(f"Overall Sentiment Score: {overall_sentiment_score:.2f} (Positive if > 0, Negative if < 0, Neutral if 0)")

    if output_file:
        print("Sentiment analysis detailed results written to", output_file)
        write_to_csv(detailed_results, output_file)

if __name__ == "__main__":
    main()
