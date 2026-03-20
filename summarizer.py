from transformers import BartForConditionalGeneration, BartTokenizer

# Load model and tokenizer once at startup
model_name = "facebook/bart-large-cnn"
tokenizer = BartTokenizer.from_pretrained(model_name)
model = BartForConditionalGeneration.from_pretrained(model_name)

def summarize_text(text, max_length=150, min_length=40):
    if len(text.split()) < 30:
        return "⚠️ Please enter longer text (at least 30 words)."

    inputs = tokenizer(text, return_tensors="pt", max_length=1024, truncation=True)
    
    summary_ids = model.generate(
        inputs["input_ids"],
        max_length=max_length,
        min_length=min_length,
        length_penalty=2.0,
        num_beams=4,
        early_stopping=True
    )
    
    summary = tokenizer.decode(summary_ids[0], skip_special_tokens=True)
    return summary