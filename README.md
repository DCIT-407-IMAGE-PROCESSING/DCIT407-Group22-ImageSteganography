
# DCIT407-Group22-ImageSteganography

## Project Overview
Image steganography project for **DCIT 407** implementing a core embedding and extraction algorithm from first principles in **NumPy**, alongside a comparison against an alternative method or parameter setting.

## Repository Structure
- ``src/`` — First-principles steganography implementation, evaluation metrics, and comparison scripts.
- ``data/samples/`` — Small sample set of test images (full dataset linked below; large raw datasets are not pushed to Git).
- ``results/`` — Side-by-side comparison images, quantitative metric summaries, and comparison charts/tables.
- ``report/`` — Project report (8–15 pages including figures, PDF or Markdown).
- ``slides/`` — Presentation slides for the 10-minute presentation, 5-minute Q&A, and live demo.

## Installation
1. Clone the repository:
   `````bash
   git clone https://github.com/DCIT-407-IMAGE-PROCESSING/DCIT407-Group22-ImageSteganography.git
   cd DCIT407-Group22-ImageSteganography

## Dataset & Sample Images
- **Source Dataset:** *Small image dataset for unsupervised clustering* (`heavensky/image-dataset-for-unsupervised-clustering` on Kaggle)
- **License:** CC0: Public Domain
- **Curation & Privacy:** Filtered locally to 40 non-person cover images (animals, food, and scenes; human and portrait photos excluded). The full working set is kept outside Git to keep the repository lightweight, while three lossless PNG cover samples are stored in `data/samples/` for smoke testing and live demos:
- `data/samples/cat.png`
- `data/samples/cave.png`
- `data/samples/sushi.png`