import os
import json
from transformers import AutoTokenizer, AutoModelForSequenceClassification, Trainer, TrainingArguments
from datasets import Dataset
import sys
import logging
# Usage: python retrain_model.py data/labeled_emails.jsonl
if len(sys.argv) < 2:
    print("Usage: python retrain_model.py <labeled_emails.jsonl>")
labeled_path = sys.argv[1]
texts = []
labels = []
# Set up logging to file (if running in Docker, logs to /app/logs/app.log)
log_path = os.environ.get("LOG_PATH", "/app/logs/app.log")
logging.basicConfig(filename=log_path, level=logging.INFO, format='[%(asctime)s] %(levelname)s: %(message)s')

with open(labeled_path, encoding="utf-8") as f:
    for idx, line in enumerate(f, 1):
        line = line.strip()
        if not line:
            continue
        try:
            entry = json.loads(line)
            texts.append(entry["text"])
            labels.append(0 if entry["label"] == "ham" else 1)
        except Exception as e:
            logging.warning(f"Skipping line {idx}: {e}")
import os
import json
from transformers import AutoTokenizer, AutoModelForSequenceClassification, Trainer, TrainingArguments
from datasets import Dataset

MODEL_NAME = "mrm8488/bert-tiny-finetuned-sms-spam-detection"
DATA_PATH = os.path.join("data", "labeled_emails.jsonl")
OUTPUT_DIR = os.path.join("data", "model")

# 1. Load labeled data
data = []
with open(DATA_PATH, "r", encoding="utf-8") as f:
    for line in f:
        entry = json.loads(line)
        if entry.get("label") in ["spam", "ham"]:
            data.append({
                "text": entry["text"],
                "label": 1 if entry["label"] == "spam" else 0
            })

if not data:
    raise ValueError("No labeled data found in labeled_emails.jsonl!")

# 2. Prepare dataset
dataset = Dataset.from_list(data)
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

def preprocess(example):
    return tokenizer(example["text"], truncation=True, padding="max_length", max_length=64)

dataset = dataset.map(preprocess, batched=True)

# 3. Load model
model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME, num_labels=2)

# 4. Training arguments
training_args = TrainingArguments(
    output_dir=OUTPUT_DIR,
    num_train_epochs=2,
    per_device_train_batch_size=8,
    save_strategy="epoch",
    logging_steps=10,
    learning_rate=2e-5,
    report_to=[],
    push_to_hub=False,
)

# 5. Trainer
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=dataset,
)

# 6. Train and save
trainer.train()
trainer.save_model(OUTPUT_DIR)
print(f"Model retrained and saved to {OUTPUT_DIR}")
