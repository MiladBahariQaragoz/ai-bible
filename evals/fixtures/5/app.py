import json
import os


def process_data(input_file, output_file):
    with open(input_file) as f:
        data = json.load(f)
    results = []
    for item in data:
        name = item.get("name", "")
        value = item.get("value", 0)
        if value > 10:
            results.append({"name": name.upper(), "value": value * 2, "status": "big"})
        elif value > 5:
            results.append({"name": name.upper(), "value": value * 2, "status": "medium"})
        else:
            results.append({"name": name.upper(), "value": value * 2, "status": "small"})
    total = 0
    for r in results:
        total = total + r["value"]
    with open(output_file, "w") as f:
        json.dump({"items": results, "total": total}, f, indent=2)
    print("Done. Wrote", len(results), "items to", output_file)


def process_data_v2(input_file, output_file):
    with open(input_file) as f:
        data = json.load(f)
    results = []
    for item in data:
        name = item.get("name", "")
        value = item.get("value", 0)
        status = "big" if value > 10 else ("medium" if value > 5 else "small")
        results.append({"name": name.upper(), "value": value * 2, "status": status})
    total = sum(r["value"] for r in results)
    with open(output_file, "w") as f:
        json.dump({"items": results, "total": total}, f, indent=2)
    print("Done. Wrote", len(results), "items to", output_file)


if __name__ == "__main__":
    process_data("input.json", "output.json")
