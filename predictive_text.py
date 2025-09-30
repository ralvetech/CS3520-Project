
from collections import defaultdict
import random

class PredictiveText:
    def __init__(self, corpus):
        self.model = self.build_model(corpus)

    def build_model(self, corpus):
        """Build a bigram (word-pair) model from corpus"""
        words = corpus.split()
        model = defaultdict(list)

        for i in range(len(words)-1):
            current_word = words[i].lower()
            next_word = words[i+1].lower()
            model[current_word].append(next_word)

        return model

    def predict(self, word, num_suggestions=3):
        """Return top suggestions for the next word"""
        word = word.lower()
        if word in self.model:
            next_words = self.model[word]
            # Pick most common next words
            suggestions = sorted(set(next_words), key=next_words.count, reverse=True)
            return suggestions[:num_suggestions]
        else:
            return ["(no suggestion)"]


sample_text = """
I am very happy today because I am learning Python.
I am very tired but I am still learning.
I love coding in Python because it is very fun.
I am going to the store today to buy myself well-deserved
shoes for my birthday beacuse I have been working really
hard this year. I enjoy stressing myself with cs modules and 
stuff.
"""

predictor = PredictiveText(sample_text)

print("Predictive Text Demo (type a word to get suggestions, 'exit' to quit)\n")

while True:
    word = input("You type: ")
    if word.lower() == "exit":
        break
    suggestions = predictor.predict(word)
    print("Suggestions:", suggestions, "\n")
