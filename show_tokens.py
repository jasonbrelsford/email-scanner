from transformers import AutoTokenizer

# Use the same model as your API
MODEL_NAME = "mrm8488/bert-tiny-finetuned-sms-spam-detection"
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

text = "Congratulations! You have won a free iPhone. Click here to claim your prize."

# Tokenize the text
encoded = tokenizer(text)

print("Input text:", text)
print("Token IDs:", encoded['input_ids'])
print("Tokens:", tokenizer.convert_ids_to_tokens(encoded['input_ids']))
