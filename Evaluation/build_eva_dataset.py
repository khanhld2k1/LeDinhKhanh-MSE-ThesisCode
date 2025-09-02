import os
import json

# Step 1: Load English–Vietnamese and English–French sentence pairs
def load_sentences(en_path, tgt_path):
    with open(en_path, encoding="utf-8") as f_en, open(tgt_path, encoding="utf-8") as f_tgt:
        en_lines = [line.strip() for line in f_en]
        tgt_lines = [line.strip() for line in f_tgt]
    return dict(zip(en_lines, tgt_lines))

# Load bilingual pairs
# en_vi_dict = load_sentences("dataset/ted2020.en.vi.en", "dataset/ted2020.en.vi.vi")
# en_fr_dict = load_sentences("dataset/ted2020.en.fr.en", "dataset/ted2020.en.fr.fr")

en_vi_dict = load_sentences("dataset/tatoeba.en.vi.en", "dataset/tatoeba.en.vi.vi")
en_fr_dict = load_sentences("dataset/tatoeba.en.fr.en", "dataset/tatoeba.en.fr.fr")

# Step 2: Find common English sentences between the two datasets
common_en = set(en_vi_dict).intersection(en_fr_dict)

# Step 3: Write trilingual aligned sentences to disk
os.makedirs("dataset", exist_ok=True)

# with open("dataset/ted2020.tri.en", "w", encoding="utf-8") as f_en, \
#      open("dataset/ted2020.tri.vi", "w", encoding="utf-8") as f_vi, \
#      open("dataset/ted2020.tri.fr", "w", encoding="utf-8") as f_fr:
    
#     for en in common_en:
#         f_en.write(en + "\n")
#         f_vi.write(en_vi_dict[en] + "\n")
#         f_fr.write(en_fr_dict[en] + "\n")

with open("dataset/tatoeba.tri.en", "w", encoding="utf-8") as f_en, \
     open("dataset/tatoeba.tri.vi", "w", encoding="utf-8") as f_vi, \
     open("dataset/tatoeba.tri.fr", "w", encoding="utf-8") as f_fr:
    
    for en in common_en:
        f_en.write(en + "\n")
        f_vi.write(en_vi_dict[en] + "\n")
        f_fr.write(en_fr_dict[en] + "\n")

# Step 4: Load the number of lines into dataset for evaluation
limit = 5000

def load_aligned_sentences(en_path, vi_path, fr_path, limit):
    with open(en_path, encoding="utf-8") as f_en, \
         open(vi_path, encoding="utf-8") as f_vi, \
         open(fr_path, encoding="utf-8") as f_fr:

        en_lines = [line.strip() for _, line in zip(range(limit), f_en)]
        vi_lines = [line.strip() for _, line in zip(range(limit), f_vi)]
        fr_lines = [line.strip() for _, line in zip(range(limit), f_fr)]
    
    return en_lines, vi_lines, fr_lines

# en_lines, vi_lines, fr_lines = load_aligned_sentences(
#     "dataset/ted2020.tri.en",
#     "dataset/ted2020.tri.vi",
#     "dataset/ted2020.tri.fr",
#     limit
# )

en_lines, vi_lines, fr_lines = load_aligned_sentences(
    "dataset/tatoeba.tri.en",
    "dataset/tatoeba.tri.vi",
    "dataset/tatoeba.tri.fr",
    limit
)

# Step 5: Build evaluation samples
dataset_test_en = []
dataset_test_vi = []
dataset_test_fr = []

for en, vi, fr in zip(en_lines, vi_lines, fr_lines):
    dataset_test_en.append((en, 'en', {'vi': vi, 'fr': fr}))
    dataset_test_vi.append((vi, 'vi', {'en': en, 'fr': fr}))
    dataset_test_fr.append((fr, 'fr', {'en': en, 'vi': vi}))

def save_json(data, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

# save_json(dataset_test_en, "dataset/dataset_test_en_5k.json")
# save_json(dataset_test_vi, "dataset/dataset_test_vi_5k.json")
# save_json(dataset_test_fr, "dataset/dataset_test_fr_5k.json")

save_json(dataset_test_en, "dataset/dataset_tatoeba_en.json")
save_json(dataset_test_vi, "dataset/dataset_tatoeba_vi.json")
save_json(dataset_test_fr, "dataset/dataset_tatoeba_fr.json")


print(f"Loaded {len(dataset_test_en)} samples for each dataset.")
