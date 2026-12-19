from summarizer import _split_text


def test_split_text_preserves_all_content():
    text = ("First paragraph. " * 500) + "\nSecond paragraph."
    chunks = _split_text(text, max_chars=500)
    assert len(chunks) > 1
    assert "".join(chunks).replace(" ", "") == text.replace(" ", "")


def test_split_text_handles_short_text():
    assert _split_text("A short sentence.") == ["A short sentence."]


def test_split_text_empty_text():
    assert _split_text("   ") == []
