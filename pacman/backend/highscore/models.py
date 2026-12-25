from pydantic import BaseModel

class HighscoreEntry(BaseModel):
    name: str
    score: int