import json
import sys
from pathlib import Path

files = {
    "large": r"./logs/base_cafe_spiral_mean_both",
    "small": r"./logs/base_cafe_spiral_mean_both_small",
}

for id, dir_name in files.items():
    dir = Path(dir_name)
    count = 0
    for dir_ in dir.iterdir():
        file = dir_ / "run.jsonl"
        with open(file, "r") as f:
            data = [json.loads(line) for line in f if line.strip()]

        for line in data:
            if (
                line.get("msg") == "llm_json_validation_error"
                or line.get("reason") == "json_validation"
                or line.get("reason") == "json_unmarshal"
            ):
                count += 1

    print(f"{id}: {count}")
