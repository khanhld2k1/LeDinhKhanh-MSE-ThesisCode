from lang_detect import detect_language
from translate_model import translate
from censor import load_badwords, censor_text

def translate_message(text):
    lang = detect_language(text)

    translated = {}

    if lang == "en":
        translated["en"] = text 
        translated["vi"] = translate(text, "en", "vi")
        translated["fr"] = translate(text, "en", "fr")
    elif lang == "vi":
        translated["vi"] = text
        translated["en"] = translate(text, "vi", "en")
        translated["fr"] = translate(text, "vi", "fr")
    elif lang == "fr":
        translated["fr"] = text
        translated["en"] = translate(text, "fr", "en")
        translated["vi"] = translate(text, "fr", "vi")
    else:
        translated["en"] = text
        translated["vi"] = translate(text, "en", "vi")
        translated["fr"] = translate(text, "en", "fr")

    return translated

def translate_message_with_censor(text):
    lang = detect_language(text)
    BADWORDS = load_badwords("bad_words/")

    translated = {}

    if lang == "en":
        translated["en"] = censor_text(text, BADWORDS) 
        translated["vi"] = censor_text(translate(text, "en", "vi"), BADWORDS)
        translated["fr"] = censor_text(translate(text, "en", "fr"), BADWORDS)
    elif lang == "vi":
        translated["vi"] = censor_text(text, BADWORDS)
        translated["en"] = censor_text(translate(text, "vi", "en"), BADWORDS)
        translated["fr"] = censor_text(translate(text, "vi", "fr"), BADWORDS)
    elif lang == "fr":
        translated["fr"] = censor_text(text, BADWORDS)
        translated["en"] = censor_text(translate(text, "fr", "en"), BADWORDS)
        translated["vi"] = censor_text(translate(text, "fr", "vi"), BADWORDS)
    else:
        translated["en"] = censor_text(text, BADWORDS)
        translated["vi"] = censor_text(translate(text, "en", "vi"), BADWORDS)
        translated["fr"] = censor_text(translate(text, "en", "fr"), BADWORDS)

    return translated