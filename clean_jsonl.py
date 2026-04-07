import json
import sys

# Usage: python clean_jsonl.py data/labeled_emails.jsonl [output.jsonl]
if len(sys.argv) < 2:
    print("Usage: python clean_jsonl.py <input.jsonl> [output.jsonl]")
    sys.exit(1)

input_path = sys.argv[1]
output_path = sys.argv[2] if len(sys.argv) > 2 else input_path

cleaned = 0
skipped = 0
with open(input_path, encoding="utf-8") as fin, open(output_path, "w", encoding="utf-8") as fout:
    for idx, line in enumerate(fin, 1):
        line = line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
            if not (isinstance(obj, dict) and "text" in obj and "label" in obj):
                raise ValueError("Missing 'text' or 'label' field")
            json.dump(obj, fout, ensure_ascii=False)
            fout.write("\n")
            cleaned += 1
        except Exception as e:
            print(f"Skipping line {idx}: {e}")
            skipped += 1
print(f"Done. Cleaned: {cleaned}, Skipped: {skipped}")
