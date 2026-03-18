import json
import datetime
from pathlib import Path
import config
from config import EXPERIMENTS_DIR


class ExperimentLogger:

    def __init__(self, name):

        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")

        self.path = EXPERIMENTS_DIR / f"{name}_{timestamp}"
        self.path.mkdir(parents=True, exist_ok=True)

    def _serialize_config(self):

        config_dict = {}

        for key in dir(config):

            if key.isupper():

                value = getattr(config, key)

                if isinstance(value, Path):
                    value = str(value)

                config_dict[key] = value

        return config_dict

    def save(self, concept, outline, article):

        experiment_data = {
            "timestamp": datetime.datetime.now().isoformat(),
            "concept": concept,
            "outline": outline,
            "article": article,
            "config": self._serialize_config()
        }

        with open(self.path / "experiment.json", "w", encoding="utf-8") as f:
            json.dump(experiment_data, f, indent=2, ensure_ascii=False)