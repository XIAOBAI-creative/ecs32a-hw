#Final project
#Victor Zhang
#
import csv
import nltk
from nltk import sent_tokenize, word_tokenize
from nltk.data import find

# Ensure NLTK 'punkt' package is downloaded for tokenization
try:
    find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)

class SentimentAnalyzer:
    
    # Starter sets for different categories of words
    _default_positive_words = [
        "happy", "joy", "delight", "love", "wonderful", "fantastic",
        "brilliant", "amazing", "excellent", "successful", "pleased", "thrilled"
    ]
    _default_negative_words = [
        "sad", "unhappy", "disappointed", "hate", "terrible", "awful",
        "horrible", "dreadful", "poor", "fail", "miserable", "depressed"
    ]
    _default_negation_words = [
        "not", "no", "never", "none", "cannot", "isn't", "aren't",
        "wasn't", "weren't", "haven't", "hasn't", "don't"
    ]
    _default_intensifiers = [
        "very", "extremely", "incredibly", "absolutely", "completely",
        "utterly", "totally", "deeply", "enormously", "exceptionally",
        "especially", "tremendously"
    ]
    _default_downtoners = [
        "slightly", "somewhat", "a bit", "barely", "hardly", "just",
        "marginally", "scarcely", "a little", "less", "rarely", "occasionally"
    ]
    # Named constants for multipliers
    INTENSIFIER_MULTIPLIER = 1.5
    DOWNTONER_MULTIPLIER = 0.5
# Initializes the SentimentAnalyzer object with lists of positive, negative
    def __init__(self, positive_words=None, negative_words=None,
                 negation_words=None, intensifiers=None, downtoners=None):
        
        self.positive_words = positive_words if positive_words is not None else self._default_positive_words
        self.negative_words = negative_words if negative_words is not None else self._default_negative_words
        self.negation_words = negation_words if negation_words is not None else self._default_negation_words
        self.intensifiers = intensifiers if intensifiers is not None else self._default_intensifiers
        self.downtoners = downtoners if downtoners is not None else self._default_downtoners
#Analyzes the sentiment of a given sentence.
    def analyze_sentence_sentiment(self, sentence, use_negation = False, use_modifiers = False):
        sentiment_score = 0
        words = word_tokenize(sentence)
        negate = False
        modifier_multiplier = 1.0

        for word in words:
            if use_negation and word.lower() in self.negation_words:
                negate = True
                continue
            if use_modifiers and word.lower() in self.intensifiers:
                modifier_multiplier = self.INTENSIFIER_MULTIPLIER
                continue
            elif use_modifiers and word.lower() in self.downtoners:
                modifier_multiplier = self.DOWNTONER_MULTIPLIER
                continue

            if word.lower() in self.positive_words:
                sentiment_score += 1 * modifier_multiplier * (-1 if negate else 1)
            elif word.lower() in self.negative_words:
                sentiment_score -= 1 * modifier_multiplier * (-1 if negate else 1)

            negate = False
            modifier_multiplier = 1.0

        if sentiment_score == int(sentiment_score):
            sentiment_score = int(sentiment_score)

        return sentiment_score       
# Determines sentiment label based on the sentiment score.
    def get_sentiment(self, sentiment_score):   
        if sentiment_score > 0:
            return 'positive'
        elif sentiment_score < 0:
            return 'negative'
        else:
            return 'neutral'
# Calculates the overall sentiment score from a list of sentiment scores.
    def calculate_overall_sentiment_score(self, sentiment_scores):
        if len(sentiment_scores) == 0:
            return 0
        return sum(sentiment_scores) / len(sentiment_scores)
#Tokenizes lines into sentences.
    def get_sentences_from_lines(self, lines_list):
        sentences = []
        for line in lines_list:
            sentences.extend(sent_tokenize(line))
        return sentences
#Main part for analysis
    def analyze_sentiment(self, text_lines_list, use_negation=False, use_modifiers=False):
    
        detailed_results = []
        sentiment_scores = []
        sentiment_counts = {'positive': 0, 'negative': 0, 'neutral': 0}

        for line in text_lines_list:
            sentences = self.get_sentences_from_lines([line])
            for sentence in sentences:
                sentiment_score = self.analyze_sentence_sentiment(sentence, use_negation, use_modifiers)
                sentiment = self.get_sentiment(sentiment_score)
                detailed_results.append({'sentiment': sentiment, 'score': sentiment_score, 'sentence': sentence})
                sentiment_scores.append(sentiment_score)
                if sentiment == 'positive':
                    sentiment_counts['positive'] += 1
                elif sentiment == 'negative':
                    sentiment_counts['negative'] += 1  
                else:
                    sentiment_counts['neutral'] += 1

        overall_sentiment_score = self.calculate_overall_sentiment_score(sentiment_scores)
        overall_sentiment = {'overall_sentiment': self.get_sentiment(overall_sentiment_score), 'score': overall_sentiment_score}

        return {'detailed_results': detailed_results, 'overall_sentiment': overall_sentiment, 'sentiment_counts': sentiment_counts}
#output in CSV    
    def write_to_csv(self, detailed_results, csv_file_path):

        with open(csv_file_path, 'w', newline='') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=['Sentiment', 'Score', 'Sentence'])
            writer.writeheader()
            for result in detailed_results:
                writer.writerow({'Sentiment': result['sentiment'], 'Score': result['score'], 'Sentence': result['sentence']})   
    def compute_moving_average(scores, window_size=3):
        """
        Computes the moving average of sentiment scores.

        Args:
            scores (list of float): The list of sentiment scores.
            window_size (int): The number of scores to include in each average calculation.

        Returns:
            list of float: A list of the moving averages.
        """
        moving_averages = []
        for i in range(len(scores)):
            if i+window_size <= len(scores):
                window_average = sum(scores[i:i+window_size]) / window_size
                moving_averages.append(window_average)
        return moving_averages


#main part
def main():
    analyzer = SentimentAnalyzer(["happy", "outstanding", "great"],["sad", "disappointing", "bad"],["not", "never"],["very", "extremely","definitely"],["somewhat", "slightly"])
        # Test case 1: Positive keyword
    assert analyzer.analyze_sentence_sentiment("This is a great day.") == 1, "Failed on positive keyword test"
        # Test case 2: Negative keyword
    assert analyzer.analyze_sentence_sentiment("This is a sad day.") == -1, "Failed on negative keyword test"
        # Test case 3: Negation of a positive word (without use_negation=True should be treated as positive)
    assert analyzer.analyze_sentence_sentiment("This day is not great.", use_negation=True) == -1, "Failed on negation test"
        # Test case 4: Modified negation of a positive word (without use_negation=True should be treated as positive)
    assert analyzer.analyze_sentence_sentiment("This is definitely not great.", use_negation=True, use_modifiers=True) == -1.5, "Failed on intensify/downtone a negation test"
        # Test case 5: Intensified positive word
    assert analyzer.analyze_sentence_sentiment("This is a very great day.", use_modifiers=True) == 1.5, "Failed on intensifier test"
        # Test case 6: Downtoned negative word
    assert analyzer.analyze_sentence_sentiment("This is somewhat disappointing.", use_modifiers=True) == -0.5, "Failed on downtoner test"
    print("All simple sentence tests passed!")
        
    canalyzer = SentimentAnalyzer(["happy", "outstanding", "great"], ["bad", "awful","disappointing"], ["not", "never"], ["very", "extremely","definitely"], ["somewhat", "slightly"])
        # Mixed sentiment with negation and modifier
    assert canalyzer.analyze_sentence_sentiment("This is a great day, but somewhat disappointing.", use_negation=True, use_modifiers=True) == 0.5, "Failed on mixed sentiment with negation and modifier"
        # Intensified positive followed by a downtoned negative
    assert canalyzer.analyze_sentence_sentiment("It was very outstanding yet slightly bad.", use_modifiers=True) == 1, "Failed on intensified positive followed by downtoned negative"
        # Negated positive followed by an unmodified negative
    assert canalyzer.analyze_sentence_sentiment("This is not happy and also awful.", use_negation=True) == -2, "Failed on negated positive followed by unmodified negative"
        # Multiple modifiers with a negation impacting different parts of the sentence
    assert canalyzer.analyze_sentence_sentiment("It was definitely not great, but somewhat bad.", use_negation=True, use_modifiers=True) == -2, "Failed on multiple modifiers with negation"
        # Sentences with neutral words and sentiment words without explicit modifiers or negations
    assert canalyzer.analyze_sentence_sentiment("The day was outstanding then turned awful.", use_negation=True, use_modifiers=True) == 0, "Failed on sentence with neutral shift"
        # Mixed sentiment with multiple modifiers and negation
    assert canalyzer.analyze_sentence_sentiment("This is extremely bad but not somewhat outstanding.", use_negation=True, use_modifiers=True) == -0.5, "Failed on mixed sentiment with multiple modifiers and negation"
        # Complex sentence with negation impacting multiple sentiment words
    assert canalyzer.analyze_sentence_sentiment("This is not happy day, but it is definitely not awful.", use_negation=True, use_modifiers=True) == 0.5, "Failed on complex sentence with negation impacting multiple sentiment words"
    print("All complex sentence tests passed!")
        # Add more tests as needed
    print("All tests passed!")

    if __name__ == "__main__":
        main()         
