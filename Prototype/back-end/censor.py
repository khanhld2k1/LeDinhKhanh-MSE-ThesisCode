# censor.py
import os
import re

def load_badwords(directory_path):
    badwords = set()
    for filename in os.listdir(directory_path):
        filepath = os.path.join(directory_path, filename)
        if os.path.isfile(filepath):
            with open(filepath, "r", encoding="utf-8") as f:
                words = [line.strip().lower() for line in f if line.strip()]
                badwords.update(words)
    return badwords

def censor_text(text, badwords):
    pattern = re.compile(r'\b(' + '|'.join(re.escape(word) for word in badwords) + r')\b', re.IGNORECASE)
    censored = pattern.sub(lambda m: '*' * len(m.group()), text)
    return censored