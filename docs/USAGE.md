# Using the Lingua Summarizer
## Automatic Text Summarization
To use the automatic text summarization feature, simply call the `summarize` method on the `Tokenizer` instance.
```python
from lingua_summarizer.tokenizer import Tokenizer

tokenizer = Tokenizer()

text = "This is a sample text to be summarized."

summary = tokenizer.summarize(text)
print(summary)
```
## Sentence Tokenization
To use the sentence tokenization feature, call the `tokenize` method on the `Tokenizer` instance.