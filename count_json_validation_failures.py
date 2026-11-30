import json
import sys
from pathlib import Path

files = {
    "Model A": r"./logs/base_cafe_spiral_mean_both",
    "Model B": r"./logs/base_cafe_spiral_mean_both_small",
}

for id, dir_name in files.items():
    dir = Path(dir_name)
    total_count = 0
    err_count = 0
    for dir_ in dir.iterdir():
        file = dir_ / "run.jsonl"
        with open(file, "r") as f:
            data = [json.loads(line) for line in f if line.strip()]

        for line in data:
            if line.get("msg") == "llm_call_start":
                total_count += 1
            if (
                line.get("msg") == "llm_json_validation_error"
                or line.get("reason") == "json_validation"
                or line.get("reason") == "json_unmarshal"
            ):
                err_count += 1

    print(f"{id} total LLM calls:          {total_count}")
    print(f"{' ' * len(id)} json validation failures: {err_count}")
    print(f"{' ' * len(id)} failure rate:             {err_count / total_count * 100}%")
    print()
