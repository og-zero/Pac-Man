from typing import List, Any
from pydantic import (BaseModel, ConfigDict, model_validator)
from ..errors import ConfigError



class LevelConfig(BaseModel):
    model_config = ConfigDict(frozen=True)
    width: int = 20
    height: int = 15

    @model_validator(mode="before")
    @classmethod
    def check_config(cls, data: Any) -> Any:
        if data["width"] not in range(10, 41):
            print("Warning: size of width is out of range.")
            print("The default value (20) will be used.\n")
            data["width"] = 20

        if data["height"] not in range(10, 30):
            print("Warning: size of height is out of range.")
            print("The default value (15) will be used.\n")
            data["height"] = 15
            
        return(data)


class GameConfig(BaseModel):
    model_config = ConfigDict(frozen=True)
    highscore_filename: str
    levels: List[LevelConfig]
    lives: int = 3
    pacgum: int = 42
    points_per_pacgum: int = 10
    points_per_super_pacgum: int = 50
    points_per_ghost: int = 200
    seed: int = 42
    level_max_time: int = 90


    @model_validator(mode="before")
    @classmethod
    def check_config(cls, data: dict):
        if not isinstance(data, dict):
            raise ConfigError("Invalid: JSON array")
        if data.get("lives") not in range(1, 9):
            print("Warning: lives value is out of range.")
            print("The default value (3) will be used.\n")
            data["lives"] = 3

        if data.get("pacgum") not in range(0, 50):
            print("Warning: nember of pacgum is out of range.")
            print("The default value (42) will be used.\n")
            data["pacgum"] = 42

        if data.get("points_per_pacgum") not in range(0, 10000):
            print("Warning: nember of points_per_pacgum is out of range.")
            print("The default value (10) will be used.\n")
            data["points_per_pacgum"] = 10

        if data.get("points_per_super_pacgum") not in range(0, 10000):
            print("Warning: nember of points_per_super_pacgum is out of range.")
            print("The default value (50) will be used.\n")
            data["points_per_super_pacgum"] = 50

        if data.get("points_per_ghost", 42) not in range(0, 10000):
            print("Warning: nember of points_per_ghost is out of range.")
            print("The default value (200) will be used.\n")
            data["points_per_ghost"] = 200

        if data.get("seed") not in range(1,  230):
            print("Warning: nember of seed is out of range.")
            print("The default value (42) will be used.\n")
            data["seed"] = 42

        if data.get("level_max_time") not in range(10,  999):
            print("Warning: nember of level_max_time is out of range.")
            print("The default value (90) will be used.\n")
            data["level_max_time"] = 90

        return data
