from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch
from langdetect import detect

model_name = "facebook/nllb-200-distilled-600M"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Using device: {device}")
model.to(device)

# Language codes used in NLLB-200
lang_map = {
    "en": "eng_Latn",
    "vi": "vie_Latn",
    "fr": "fra_Latn"
}

def detect_language(text):
    try:
        return detect(text)
    except:
        return None

def translate(text, src_lang, tgt_lang):
    src_lang_code = lang_map[src_lang]
    tgt_lang_code = lang_map[tgt_lang]

    tokenizer.src_lang = src_lang_code
    inputs = tokenizer(text, return_tensors="pt").to(device)

    # Dynamically get the token ID of the target language
    forced_bos_token_id = tokenizer.convert_tokens_to_ids(tgt_lang_code)

    outputs = model.generate(
        **inputs,
        forced_bos_token_id=forced_bos_token_id,
        max_length=128
    )

    return tokenizer.batch_decode(outputs, skip_special_tokens=True)[0]
