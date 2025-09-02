from opustools import OpusRead
import os

# Ensure TED2020 is in your current directory or provide full path
TED2020_DIR = "TED2020"

# Make output directory if not exists
os.makedirs("dataset", exist_ok=True)

# Extract English–Vietnamese
reader_en_vi = OpusRead(
    directory=TED2020_DIR,
    source='en',
    target='vi',
    write=('dataset/ted2020.en.vi.en', 'dataset/ted2020.en.vi.vi'),
    write_mode='moses',
    suppress_prompts=True
)
reader_en_vi.printPairs()

# Extract English–French
reader_en_fr = OpusRead(
    directory=TED2020_DIR,
    source='en',
    target='fr',
    write=('dataset/ted2020.en.fr.en', 'dataset/ted2020.en.fr.fr'),
    write_mode='moses',
    suppress_prompts=True
)
reader_en_fr.printPairs()
