from transformers import MarianMTModel, MarianTokenizer
import torch
from langdetect import detect

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# Mapping of language pairs to their corresponding model names
marian_models = {
    ("en", "vi"): "Helsinki-NLP/opus-mt-en-vi",
    ("vi", "en"): "Helsinki-NLP/opus-mt-vi-en",
    ("en", "fr"): "Helsinki-NLP/opus-mt-en-fr",
    ("fr", "en"): "Helsinki-NLP/opus-mt-fr-en",
    ("vi", "fr"): "Helsinki-NLP/opus-mt-vi-fr",
    ("fr", "vi"): "Helsinki-NLP/opus-mt-fr-vi",
}

def detect_language(text):
    try:
        return detect(text)
    except:
        return None

# Cache for loaded models and tokenizers
loaded_models = {}

def translate(text, src_lang, tgt_lang):
    pair = (src_lang, tgt_lang)
    if pair not in marian_models:
        raise ValueError(f"Unsupported language pair: {pair}")

    model_name = marian_models[pair]

    # Load model/tokenizer if not already cached
    if model_name not in loaded_models:
        tokenizer = MarianTokenizer.from_pretrained(model_name)
        model = MarianMTModel.from_pretrained(model_name).to(device)
        loaded_models[model_name] = (tokenizer, model)
    else:
        tokenizer, model = loaded_models[model_name]

    # Encode, generate, decode
    inputs = tokenizer(text, return_tensors="pt", padding=True, truncation=True).to(device)
    translated = model.generate(**inputs, max_length=128)
    output = tokenizer.decode(translated[0], skip_special_tokens=True)

    return output
