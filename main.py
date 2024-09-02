from lingua_summarizer.tokenizer import sentence_tokenization, part_of_speech_tagging


def main():
    text = "This is a sample text for testing the tokenizer. It has multiple sentences."
    sentences = sentence_tokenization(text)
    pos_tags = part_of_speech_tagging(text)
    print(sentences)
    print(pos_tags)

if __name__ == '__main__':
    main()
