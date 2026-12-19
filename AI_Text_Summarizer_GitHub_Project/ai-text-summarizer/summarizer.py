from llm_handler import generate_summary

CHUNK_SIZE = 12_000


def _split_text(text, max_chars=CHUNK_SIZE):
    """Split long input into manageable chunks, preferably at paragraph boundaries."""
    remaining = text.strip()
    chunks = []
    while len(remaining) > max_chars:
        cut = remaining.rfind("\n", 0, max_chars)
        if cut < max_chars // 2:
            cut = remaining.rfind(". ", 0, max_chars)
        if cut < max_chars // 2:
            cut = max_chars
        else:
            cut += 1
        chunks.append(remaining[:cut].strip())
        remaining = remaining[cut:].strip()
    if remaining:
        chunks.append(remaining)
    return chunks


def summarize_text(text, style="medium"):
    instructions = {
        "short": "Write a very brief summary in 2–4 sentences. Include only the central idea and essential facts.",
        "medium": "Write a clear summary in one or two concise paragraphs. Include the main ideas and important supporting details.",
        "detailed": "Write a structured, comprehensive summary with the main ideas, important facts, explanations, and conclusions. Use bullets where useful."
    }
    if style not in instructions:
        style = "medium"

    chunks = _split_text(text)
    if len(chunks) == 1:
        return generate_summary(chunks[0], instructions[style])

    # Summarize each section first, then combine the section summaries.
    partials = [generate_summary(chunk, "Summarize this section, preserving its important facts and meaning.") for chunk in chunks]
    combined = "\n\n".join(partials)
    return generate_summary(
        combined,
        instructions[style] + " Combine the section summaries without repeating points. Do not add facts that are not in the supplied text."
    )
