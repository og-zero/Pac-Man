from typing import List, Any
from pydantic import (BaseModel, ConfigDict, model_validator)
from ..errors import ConfigError
from ..log import warn



class LevelConfig(BaseModel):
    model_config = ConfigDict(frozen=True)
    width: int = 20
    height: int = 15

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
    def check_value_exist(cls, data: dict):

        if not isinstance(data, dict):
            raise ConfigError("Invalid: JSON object expected")

        defaults = {
            "highscore_filename": "highscores.json",
            "levels": [
                {"width": 15, "height": 10},
                {"width": 20, "height": 10},
                {"width": 30, "height": 15},
                {"width": 40, "height": 20}
            ],
            "lives": 3,
            "pacgum": 42,
            "points_per_pacgum": 10,
            "points_per_super_pacgum": 50,
            "points_per_ghost": 200,
            "seed": 42,
            "level_max_time": 90,
            "frightened_speed_factor": 0.5,
            "ghost_respawn_time": 3,
            "player_speed": 20,
            "ghost_speed": 10
        }

        for key, value in defaults.items():
            if key not in data:
                warn(
                    f"There's no value named '{key}'.\n"
                    f"Creating '{key}' with default value ({value}) will be used.\n"
                )
                data[key] = value

        return data
       
  
    @model_validator(mode="before")
    @classmethod
    def check_config(cls, data: dict):

        if not isinstance(data, dict):
            raise ConfigError("Invalid: JSON object expected")

        if (
            not isinstance(data.get("highscore_filename"), str)
            or not data["highscore_filename"].endswith(".json")
        ):
            warn("Invalid highscore_filename.\nThe default value (highscores.json) will be used.\n")
            data["highscore_filename"] = "highscores.json"

        if type(data.get("lives")) is not int or data["lives"] not in range(1, 9):
            warn("lives value is not in the range.\nThe default value (3) will be used.\n")
            data["lives"] = 3

        if type(data.get("pacgum")) is not int or data["pacgum"] not in range(0, 50):
            warn("number of pacgum is not in the range.\nThe default value (42) will be used.\n")
            data["pacgum"] = 42

        if type(data.get("points_per_pacgum")) is not int or data["points_per_pacgum"] not in range(0, 10000):
            warn("points_per_pacgum value is not in the range.\nThe default value (10) will be used.\n")
            data["points_per_pacgum"] = 10

        if type(data.get("points_per_super_pacgum")) is not int or data["points_per_super_pacgum"] not in range(0, 10000):
            warn("points_per_super_pacgum value is not in the range.\nThe default value (50) will be used.\n")
            data["points_per_super_pacgum"] = 50

        if type(data.get("points_per_ghost")) is not int or data["points_per_ghost"] not in range(0, 10000):
            warn("points_per_ghost value is not in the range.\nThe default value (200) will be used.\n")
            data["points_per_ghost"] = 200

        if type(data.get("seed")) is not int or data["seed"] not in range(1, 230):
            warn("seed value is not in the range.\nThe default value (42) will be used.\n")
            data["seed"] = 42

        if type(data.get("level_max_time")) is not int or data["level_max_time"] not in range(10, 999):
            warn("level_max_time value is not in the range.\nThe default value (90) will be used.\n")
            data["level_max_time"] = 90

        if (
            type(data.get("frightened_speed_factor")) not in (int, float)
            or not 0 < data["frightened_speed_factor"] <= 1
        ):
            warn("Invalid frightened_speed_factor.\nThe default value (0.5) will be used.\n")
            data["frightened_speed_factor"] = 0.5

        if type(data.get("ghost_respawn_time")) not in (int, float) or data["ghost_respawn_time"] < 0:
            warn("Invalid ghost_respawn_time.\nThe default value (3) will be used.\n")
            data["ghost_respawn_time"] = 3

        if type(data.get("player_speed")) not in (int, float) or data["player_speed"] <= 0:
            warn("Invalid player_speed.\nThe default value (20) will be used.\n")
            data["player_speed"] = 20

        if type(data.get("ghost_speed")) not in (int, float) or data["ghost_speed"] <= 0:
            warn("Invalid ghost_speed.\nThe default value (10) will be used.\n")
            data["ghost_speed"] = 10

        if not isinstance(data.get("levels"), list) or not data["levels"]:
            warn("Invalid levels.\nThe default levels will be used.\n")
            data["levels"] = [
                {"width": 15, "height": 10},
                {"width": 20, "height": 10},
                {"width": 30, "height": 15},
                {"width": 40, "height": 20}
            ]

        else:
            for level in data["levels"]:
                if (
                    not isinstance(level, dict)
                    or type(level.get("width")) is not int
                    or type(level.get("height")) is not int
                    or level["width"] <= 0
                    or level["height"] <= 0
                ):
                    warn("Invalid level dimensions.\nThe default levels will be used.\n")
                    data["levels"] = [
                        {"width": 15, "height": 10},
                        {"width": 20, "height": 10},
                        {"width": 30, "height": 15},
                        {"width": 40, "height": 20}
                    ]
                    break

        return data
