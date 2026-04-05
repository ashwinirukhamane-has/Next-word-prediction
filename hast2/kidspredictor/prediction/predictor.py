import random
from collections import defaultdict
import re

# A simple corpus for kids 3-6
CORPUS = [
    "I am happy", "I am sad", "I am hungry", "I am playing", "I am reading",
    "The cat sat on the mat", "The dog barks", "The big red dog",
    "I like apples", "I like bananas", "I like ice cream", "I like toys",
    "What is your name", "Where are you", "Here I am",
    "Look at the bird", "Look at me", "Can you help me",
    "I love my family", "I love my mom", "I love my dad",
    "Let us play a game", "Let us read a book",
    "It is a sunny day", "It is raining",
    "1 2 3 4 5", "A B C D E", "Red green blue yellow"
]

class SimplePredictor:
    def __init__(self):
        self.bigrams = defaultdict(lambda: defaultdict(int))
        self.trigrams = defaultdict(lambda: defaultdict(int))
        self.vocab = set()
        self._train()

    def _train(self):
        for sentence in CORPUS:
            tokens = re.findall(r'\b\w+\b', sentence.lower())
            for i in range(len(tokens) - 1):
                self.bigrams[tokens[i]][tokens[i+1]] += 1
                self.vocab.add(tokens[i])
                self.vocab.add(tokens[i+1])
                
            for i in range(len(tokens) - 2):
                pair = (tokens[i], tokens[i+1])
                self.trigrams[pair][tokens[i+2]] += 1

    def predict_next(self, text, num_suggestions=4):
        tokens = re.findall(r'\b\w+\b', text.lower())
        if not tokens:
            return random.sample(["i", "the", "look", "what"], min(4, num_suggestions))
            
        suggestions = {}
        
        # 1. Trigram model (if 2+ words)
        if len(tokens) >= 2:
            last_two = (tokens[-2], tokens[-1])
            if last_two in self.trigrams:
                for word, count in self.trigrams[last_two].items():
                    suggestions[word] = suggestions.get(word, 0) + count * 5  # weight trigrams higher
                    
        # 2. Bigram model
        last_word = tokens[-1]
        if last_word in self.bigrams:
            for word, count in self.bigrams[last_word].items():
                suggestions[word] = suggestions.get(word, 0) + count * 2
                
        # 3. Fallback to common words if not enough suggestions
        common_next = ["and", "the", "a", "is", "to", "my"]
        
        # Sort by weight
        sorted_suggestions = sorted(suggestions.items(), key=lambda x: x[1], reverse=True)
        top_words = [word for word, count in sorted_suggestions]
        
        # Fill remaining slots with fallbacks avoiding duplicates
        for w in common_next:
            if len(top_words) >= num_suggestions:
                break
            if w not in top_words and w != last_word:
                top_words.append(w)
                
        return top_words[:num_suggestions]

predictor_instance = SimplePredictor()
