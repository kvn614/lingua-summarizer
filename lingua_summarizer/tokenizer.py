import nltk
from nltk.tokenize import sent_tokenize, word_tokenize


def sentence_tokenization(text):
    return sent_tokenize(text)


def part_of_speech_tagging(text):
    tokens = word_tokenize(text)
    return nltk.pos_tag(tokens)
