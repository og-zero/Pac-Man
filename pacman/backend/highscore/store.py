from  pathlib import Path
from .models import HighscoreEntry
from ..errors import ConfigError
from ..log import warn 
from pathlib import Path
from .validation import (clean_name, 
                         is_valid_name, 
                         is_valid_score)
import json
import os

MAX_ENTRIES = 10

class HighscoreStore:
    def __init__(self, path):
        self.path = path
        self.entries = []
        
        
    def load(self):
        path = Path(self.path)
        
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
                
        except FileNotFoundError:
            return
        except (OSError, UnicodeEncodeError, json.JSONDecodeError) as e:
            warn(f"Highscore file unreadable ({e}), starting empty")
            return

        if not isinstance(data, list):
            warn("Highscore file is not a list, starting empty")
            return
        
        for raw in data:
            entrie = self.parse_entry(raw)
            if not entrie:
                warn(f"Skipping invalid highscore entry: {raw!r}")
                continue
            
            self.entries.append(entrie)
        
        return self.sort_and_trim()
    
    
    def sort_and_trim(self):
        self.entries.sort(key=lambda s: s.score, reverse=True)
        del self.entries[MAX_ENTRIES:]
        
        
    def parse_entry(self, raw):
        """Turn one raw dict into a HighscoreEntry, or None if invalid."""
        if not isinstance(raw, dict):
            return None

        name = raw.get("name")
        score = raw.get("score")

        if not isinstance(name, str):
            return None
        name = clean_name(name)

        if not is_valid_name(name) or not is_valid_score(score):
            return None

        return HighscoreEntry(name=name, score=score)

    
    def qualifies(self, score):
        """True if this score would enter the top MAX_ENTRIES."""
        if not is_valid_score(score):
            return False
        if len(self.entries) < MAX_ENTRIES:
            return True
        
        return score > self.entries[-1].score
    
    
    def add(self, name, score):
        entry = self.parse_entry({"name": name, "score": score})
        
        if entry is None:
            warn(f"Refused highscore: name={name!r}, score={score!r}")
            return False
        
        self.entries.append(entry)
        
        self.sort_and_trim()
        
        return True
    
    
    def top(self):
        return self.entries
    
    
    def save(self):
        path = Path(self.path)
        temp_path = path.with_name(path.name + ".tmp")
        
        print(self.entries)
        data = [{"name": e.name, "score": e.score} for e in self.entries]
        
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            
            with open(temp_path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
                f.flush()
                os.fsync(f.fileno())
            
            os.replace(temp_path, path)
        
            return True
        except OSError as e:
            warn(f"Could not save highscores ({e}), keeping them in memory")
            try:
                temp_path.unlink(missing_ok=True) #unlink is a deleted file older methode on unix
            except OSError:
                pass
            return False
        
    
# store = HighscoreStore("test_scores.json")

# for i in range(10):
#     store.add(f"P{i}", 100 * (i + 1))      # scores 100 to 1000

# print(store.qualifies(50))     # False: worse than the 10th (100)
# print(store.qualifies(100))    # False: tie with the 10th
# print(store.qualifies(150))    # True

# store.add("ZERO", 150)
# print(store.top()[-1])         # the 10th is now ZERO with 150 (100 was cut)

# print(store.add("", 999))           # False: empty name (unless clean_name gives a default)
# print(store.add("ZERO", -5))        # False: negative
# print(store.add("ZERO", True))      # False: bool
    
    