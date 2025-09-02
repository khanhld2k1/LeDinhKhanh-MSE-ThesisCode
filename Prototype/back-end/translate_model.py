# translate_model.py
import torch
from transformers import MBartForConditionalGeneration, MBart50Tokenizer

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

model_name = "facebook/mbart-large-50-many-to-many-mmt"
tokenizer = MBart50Tokenizer.from_pretrained(model_name, cache_dir="./hf_cache")
model = MBartForConditionalGeneration.from_pretrained(model_name).to(device)

lang_map = {
    "en": "en_XX",
    "fr": "fr_XX",
    "vi": "vi_VN",
}

def translate(text, src_lang, tgt_lang):
    tokenizer.src_lang = lang_map[src_lang]
    encoded = tokenizer(text, return_tensors="pt").to(device)
    generated_tokens = model.generate(
        **encoded,
        forced_bos_token_id=tokenizer.lang_code_to_id[lang_map[tgt_lang]]
    )
    return tokenizer.batch_decode(generated_tokens, skip_special_tokens=True)[0]
