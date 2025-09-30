
from collections import defaultdict
import random

class PredictiveText:
    def __init__(self, corpus):
        #this is a dictionary where key = current word, value = possible next wprds from our data sample.
        #defaultdict(list) automatically creates an empty list if the key DNE
        self.model = self.build_model(corpus)

    def build_model(self, corpus):
        """Build a bigram (word-pair) model from corpus"""
        
        words = corpus.split()  # split text into words
        model = defaultdict(list)  #create an empty mapping for word->next words

        for i in range(len(words)-1):  #loop through all the words except the last one
            current_word = words[i].lower()  #lowercase the current word
            next_word = words[i+1].lower() #lower case the next word
            model[current_word].append(next_word) #add the next to the list for this word

        return model  #return the completeed model i.e. dictionary of word -> list of next words

    def predict(self, word, num_suggestions=3):
        """Return top suggestions for the next word"""
        word = word.lower()  #converts the input text to lowercase and split into words
        if word in self.model:   #if the word exists in our model
            next_words = self.model[word] #get all the words that followed this word in out model training
            suggestions = sorted(set(next_words), key=next_words.count, reverse=True) #sort unique words by how often they appear, sorted by their modality
            return suggestions[:num_suggestions] #return only the top suggestions
        else:
            return ["(no suggestion)"]  #if word is not found, return default message.

#below is sample text used to train the model. Could be added to at free will to test the model further
sample_text = """
I am very happy today because I am learning Python.
I am very tired but I am still learning.
I love coding in Python because it is very fun.
I am going to the store today to buy myself well-deserved
shoes for my birthday beacuse I have been working really
hard this year. I enjoy stressing myself with cs modules and 
stuff.
"""

predictor = PredictiveText(sample_text) #a predictor object using the sample text

print("Predictive Text Demo (type a word to get suggestions, 'exit' to quit)\n")

#iterative loop for user input
while True:
    word = input("You type: ")  #ask the user to type a word
    if word.lower() == "exit": #if the user types exit, break the loop 
        break
    suggestions = predictor.predict(word)  #get suggestions for the entered word
    print("Suggestions:", suggestions, "\n")  #print the suggestions

