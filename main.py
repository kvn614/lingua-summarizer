import nltk
from nltk.tokenize import word_tokenize
from transformers import pipeline

# Initialize the summarization pipeline
summarizer = pipeline('summarization')

def summarize_text(text):
    # Tokenize the input text
    tokens = word_tokenize(text)
    # Summarize the input text
    summary = summarizer(text, max_length=50, min_length=30, do_sample=False)
    return summary

# Example usage
if __name__ == '__main__':
    text = 'This is a sample text to be summarized.'
    summary = summarize_text(text)
    print(summary)