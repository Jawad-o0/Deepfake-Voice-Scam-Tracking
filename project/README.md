# VoiceTrace
Deepfake Voice Scam Tracking Under Distance, Noise, and Compression

Ahsan Kamran (005), Jawad Ali (015), Hassan Mustufa (012).

Educational analysis of authorized recordings using the proposed models:
- facebook/wav2vec2-base-960h acoustic embeddings
- garystafford/wav2vec2-deepfake-voice-detector synthetic-speech scores
- ChromaDB cosine reference search, BFS clusters and Dijkstra paths
- RMS, optional matched-noise SNR, CSV reports and comparison plots

## Current status
See [PROGRESS.md](PROGRESS.md). Code exists; model execution on group audio and final experimental validation are pending. No experimental outcomes are supplied.

## Run
1. Upload VoiceTrace_MVP.ipynb to Google Colab.
2. Choose a GPU runtime if available and execute cells in order.
3. Upload recordings named as described in docs/RECORDING_GUIDE.md.
4. Inspect actual outputs and download the results archive.
5. Upload VoiceTrace_Dashboard.py using Colab's Files sidebar.
6. After completing the notebook, run this in a new cell:
   %run /content/VoiceTrace_Dashboard.py
7. Download the generated HTML and open it in a browser. It works offline.

OPUS support requires FFmpeg. WAV conversions preserve decoded amplitude; converting lossy audio cannot restore lost detail.

## Validation
Run: python -m unittest discover -s tests -v
Checks cover notebook syntax, BFS, and Dijkstra; they do not load AI models.

## Interpretation
SCAM_CLONE and REAL_VOICE are classifier flags, not verified fraud findings. The 0.50 fake-score and 0.75 graph thresholds are demonstration settings. ASR embeddings are not validated speaker verification. Similarity paths are not chronological transformation histories.

## Data
Audio is excluded from version control. Keep participant recordings and outputs locally. Obtain permission for each sample. Generic synthetic speech must not be labeled as a group member's clone.

AI assisted code and documentation. Team members must run, inspect and understand results before presenting them.
