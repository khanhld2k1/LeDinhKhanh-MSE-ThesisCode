import numpy as np
import json
from tqdm import tqdm
from nltk.translate.bleu_score import sentence_bleu, SmoothingFunction
# from feature_for_evaluation_mbart import detect_language, translate
# from feature_for_evaluation_nllb200 import detect_language, translate
# from feature_for_evaluation_m2m100 import detect_language, translate
from feature_for_evaluation_marian_mt import detect_language, translate

with open("dataset/dataset_tatoeba_en.json", encoding="utf-8") as f:
    dataset_test_en = json.load(f)
with open("dataset/dataset_tatoeba_vi.json", encoding="utf-8") as f:
    dataset_test_vi = json.load(f)
with open("dataset/dataset_tatoeba_fr.json", encoding="utf-8") as f:
    dataset_test_fr = json.load(f)

def evaluate_language_detection(dataset):
    correct = 0
    total = len(dataset)
    for text, true_lang, _ in tqdm(dataset, desc="Detecting Language"):
        try:
            pred_lang = detect_language(text)
        except:
            pred_lang = None
        
        if pred_lang == true_lang:
            correct += 1
    accuracy = correct / total if total > 0 else 0
    return accuracy

def evaluate_translation(dataset, src_lang, tgt_lang, batch_size=16):
    bleu_scores = []
    total_translations = 0
    smoothie = SmoothingFunction().method4

    for text, true_src_lang, target_refs in tqdm(dataset, desc=f"{src_lang} → {tgt_lang} Translating", unit="sentence"):
        # Translate
        candidate = translate(text, src_lang, tgt_lang)
        reference = target_refs[tgt_lang]

        # Prepare tokens
        reference_tokens = [reference.split()]
        candidate_tokens = candidate.split()

        # BLEU score
        bleu = sentence_bleu(reference_tokens, candidate_tokens, smoothing_function=smoothie)
        bleu_scores.append(bleu)

        total_translations += 1

    avg_bleu = np.mean(bleu_scores) if bleu_scores else 0
    return avg_bleu, total_translations


def combined_evaluation(dataset, src_lang, tgt_lang, alpha=0.5):
    lang_acc = evaluate_language_detection(dataset)
    avg_bleu, count = evaluate_translation(dataset, src_lang, tgt_lang)
    combined_score_bleu = alpha * lang_acc + (1 - alpha) * avg_bleu

    print(f"Language Detection Accuracy: {lang_acc:.4f}")
    print(f"Average BLEU Score: {avg_bleu:.4f} over {count} translations")
    print(f"Combined Score (BLEU-weighted): {combined_score_bleu:.4f}")

    return {
        "lang_acc": lang_acc,
        "avg_bleu": avg_bleu,
        "combined_bleu": combined_score_bleu,
    }

if __name__ == "__main__":
    combined_evaluation(dataset_test_en, "en", "vi")
    combined_evaluation(dataset_test_en, "en", "fr")
    combined_evaluation(dataset_test_vi, "vi", "en")
    combined_evaluation(dataset_test_vi, "vi", "fr")
    combined_evaluation(dataset_test_fr, "fr", "en")
    combined_evaluation(dataset_test_fr, "fr", "vi")    