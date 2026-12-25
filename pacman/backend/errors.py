class PacmanError(Exception):
    """Base exception for all Pacman-related errors."""


class ConfigError(PacmanError):
    """Raised  the confwheniguration is invalid."""


class MazeGenerationError(PacmanError):
    """Raised when maze generation fails."""


class HighscoreError(PacmanError):
    """Raised when highscore operations fail."""
    
    
class InvalidTransitionError(PacmanError):
    """Raised when a state machine attempts a disallowed transition."""
    