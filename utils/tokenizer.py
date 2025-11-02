# File: util/tokenizer.py

import nltk
from nltk.tokenize import word_tokenize


class Tokenizer:
    def __init__(self, text_data):
        def split_text(text):
            tokens = []
            for line in text.splitlines():
                tokens.extend(word_tokenize(line))
                tokens.append('\n')
            return tokens

        unique_tokens = sorted(list(set(split_text(text_data))))
        self.token_to_index = {token: index for index, token in enumerate(unique_tokens)}
        self.index_to_token = {index: token for token, index in self.token_to_index.items()}

    def encode(self, text):
        tokens = []
        for line in text.splitlines():
            tokens.extend(word_tokenize(line))
            tokens.append('\n')

        return [self.token_to_index[token] for token in tokens if token in self.token_to_index]

    def decode(self, indices):
        tokens = [self.index_to_token[index] for index in indices]
        return " ".join(tokens)