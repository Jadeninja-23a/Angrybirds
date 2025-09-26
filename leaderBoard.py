import json
import os
#import

class Leaderboard:
    #initialize
    def __init__(self, filename="leaderboard.json", max_entries=10):
        self.filename = filename
        self.max_entries = max_entries
        self.scores = []
        self.load()

    def load(self):
        #load values from file and keep it in scores
        if os.path.exists(self.filename):
            with open(self.filename, "r") as f:
                self.scores = json.load(f)
        else:
            self.scores = []

    def save(self):
        #save file 
        with open(self.filename, "w") as f:
            json.dump(self.scores, f, indent=4)

    def add_score(self, name, score):
        #add score to file 
        self.scores.append({"name": name, "score": score})
        self.scores = sorted(self.scores, key=lambda x: x["score"], reverse=True)[:self.max_entries]
        self.save()

    def get_scores(self):
        return self.scores
