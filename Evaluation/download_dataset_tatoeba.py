from opustools import OpusRead
import os

# Ensure tatoeba is in your current directory or provide full path
TATOEBA_DIR = "Tatoeba"

# Make output directory if not exists
os.makedirs("dataset", exist_ok=True)

# Extract English–Vietnamese
reader_en_vi = OpusRead(
    directory=TATOEBA_DIR,
    source='en',
    target='vi',
    write=('dataset/tatoeba.en.vi.en', 'dataset/tatoeba.en.vi.vi'),
    write_mode='moses',
    suppress_prompts=True
)
reader_en_vi.printPairs()

# Extract English–French
reader_en_fr = OpusRead(
    directory=TATOEBA_DIR,
    source='en',
    target='fr',
    write=('dataset/tatoeba.en.fr.en', 'dataset/tatoeba.en.fr.fr'),
    write_mode='moses',
    suppress_prompts=True
)
reader_en_fr.printPairs()
