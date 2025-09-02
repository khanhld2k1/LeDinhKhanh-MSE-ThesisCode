import torch
from langdetect import detect
from transformers import MBartForConditionalGeneration, MBart50TokenizerFast

model_name = "facebook/mbart-large-50-many-to-many-mmt"
model = MBartForConditionalGeneration.from_pretrained(model_name)
tokenizer = MBart50TokenizerFast.from_pretrained(model_name)

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Using device: {device}")
model.to(device)

def detect_language(text):
    try:
        return detect(text)
    except:
        return None

langdetect_to_mbart = {
    "en": "en_XX",
    "fr": "fr_XX",
    "vi": "vi_VN",
}

def translate(text, src_lang, tgt_lang):
    tokenizer.src_lang = langdetect_to_mbart[src_lang]
    encoded = tokenizer(text, return_tensors="pt").to(device)
    generated_tokens = model.generate(
        **encoded,
        forced_bos_token_id=tokenizer.lang_code_to_id[langdetect_to_mbart[tgt_lang]]
    )
    return tokenizer.batch_decode(generated_tokens, skip_special_tokens=True)[0]