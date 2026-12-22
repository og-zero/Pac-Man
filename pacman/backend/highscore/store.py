from  pathlib import Path
from .models import HighscoreEntry
from ..errors import ConfigError
from ..log import warn 
from .validation import (clean_name, 
                         is_valid_name, 
                         is_valid_score)
import json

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
        
        self.entries.sort(key=lambda s: s.score, reverse=True)
        
        return self.entries[:MAX_ENTRIES]
        
        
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
            
    
    
    