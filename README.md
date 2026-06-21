# Lingua Summarizer
A text summarization tool utilizing transformers and nltk.

## Features
- Automatic text summarization
- Sentence tokenization
- Part-of-speech tagging

## Installation
To install the lingua-summarizer, run the following command:
```bash
pip install -r requirements.txt
```

## Usage
```python
from lingua_summarizer.tokenizer import Tokenizer

tokenizer = Tokenizer()

text = "This is a sample text to be summarized."

tokenized_text = tokenizer.tokenize(text)
print(tokenized_text)
```

## Contributing
Please refer to the contributing guidelines in the future CONTRIBUTING.md file.