# Luganda speech recognition across two test sets

Mariam Nassuna · Makerere AI Lab mentorship · October 2026

How much does the measured performance of a fine-tuned Whisper Small checkpoint change when the test set changes? I evaluated the same checkpoint on 1,207 Luganda recordings and repeated the evaluation after restoring the saved model in a fresh session.

| Test set | Clips | Hours | Normalized WER | Normalized CER | Raw WER |
| --- | ---: | ---: | ---: | ---: | ---: |
| WAXAL | 502 | 2.88 | 29.42% | 8.42% | 35.60% |
| FLEURS | 705 | 3.23 | 52.56% | 13.61% | 53.18% |

The word error rate (WER) was 23.14 percentage points higher on FLEURS. Substitutions accounted for most errors on both sets. The gap alone cannot identify a cause. A useful next experiment would compare error rates within matched recording lengths and inspect how each dataset transcribes numbers and punctuation.

## Check the results

Run `python3 verify.py` from this directory. It recomputes corpus WER from the original substitution, deletion and insertion counts in [metrics.csv](metrics.csv). This check runs offline using the Python standard library. The CSV also records character error rate (CER) and raw scores from the independent run.

## Use the original scoring code

[score.py](score.py) extracts the normalization and scoring functions from my Week 4 independent evaluation notebook. In a Python virtual environment, run:

```sh
python3 -m pip install -r requirements.txt
python3 score.py
```

The script runs small scoring tests. To evaluate aligned lists of local reference and predicted strings, import `score_pairs` from `score`. Each item represents one utterance. The normalized scores use NFC, case folding, apostrophe normalization, punctuation and symbol handling, and whitespace collapse.

## Experimental setup

- I checked WAXAL clip lengths, transcript completeness and speaker overlap across splits.
- Test data: [WAXAL](https://huggingface.co/datasets/google/WaxalNLP) (`lug_asr`, revision `5f4d8ca24f2b9d168b2ee545f1febaaff4b40580`) and [FLEURS](https://huggingface.co/datasets/google/fleurs) (`lg_ug`, revision `70bb2e84b976b7e960aa89f1c648e09c59f894dd`).
- The original run used Transformers 4.57.1 with greedy decoding, one beam, no timestamps and a maximum length of 448 tokens. The language token mapping was specific to the saved checkpoint. I checked the decoder prefix during inference.
- Source: Week 4 independent evaluation, 25 October 2026. The aggregate CSV preserves the two test rows from the saved report.

This private project covers scoring and aggregate verification. Repeating inference requires the original fine-tuned checkpoint, processor and authorized access to the datasets. Audio, transcripts, predictions, Drive identifiers and model files stay outside this repository.
