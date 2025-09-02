from transformers import M2M100Tokenizer, M2M100ForConditionalGeneration
import torch
from langdetect import detect

model_name = "facebook/m2m100_418M"

# Load model and tokenizer
tokenizer = M2M100Tokenizer.from_pretrained(model_name)
model = M2M100ForConditionalGeneration.from_pretrained(model_name)
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = model.to(device)

# Language code map (ISO 639-1 codes)
lang_map = {
    "en": "en",
    "vi": "vi",
    "fr": "fr"
}

def detect_language(text):
    try:
        return detect(text)
    except:
        return None

def translate(text, src_lang, tgt_lang):
    tokenizer.src_lang = lang_map[src_lang]
    encoded = tokenizer(text, return_tensors="pt").to(device)

    # Get BOS token for target language
    tgt_lang_code = lang_map[tgt_lang]
    forced_bos_token_id = tokenizer.lang_code_to_id[tgt_lang_code]

    output = model.generate(
        **encoded,
        forced_bos_token_id=forced_bos_token_id,
        max_length=128
    )

    return tokenizer.decode(output[0], skip_special_tokens=True)
