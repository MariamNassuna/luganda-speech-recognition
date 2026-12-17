"""Scoring functions from the Week 4 Luganda evaluation."""
import unicodedata
import jiwer

def scoring_text(text):
    text = unicodedata.normalize("NFC",text).casefold().replace("’", "'").replace("‘", "'")
    text = "".join(" " if unicodedata.category(c)[0] in {"P","S"} and c != "'" else c for c in text)
    return " ".join(text.split())
def score_pairs(refs, hyps):
    assert refs and len(refs) == len(hyps)
    nr,nh = [scoring_text(x) for x in refs],[scoring_text(x) for x in hyps]
    w = jiwer.process_words(nr,nh)
    c = jiwer.process_characters(nr,nh)
    return dict(wer_percent=100*w.wer, cer_percent=100*c.cer,
        raw_wer_percent=100*jiwer.wer(refs,hyps),raw_cer_percent=100*jiwer.cer(refs,hyps),
        substitutions=w.substitutions,deletions=w.deletions,insertions=w.insertions,
        reference_words=w.hits+w.substitutions+w.deletions,
        blank_normalized_references=sum(not x for x in nr))

if __name__ == "__main__":
    assert scoring_text("Eby’obulamu, COVID-19!") == "eby'obulamu covid 19"
    assert score_pairs(["abaana bali wano"],["abaana bali wano"])["wer_percent"] == 0
    assert abs(score_pairs(["abaana bali wano"],["abantu bali wano"])["wer_percent"]-100/3)<1e-8
    print("Normalization and scoring checks passed.")
