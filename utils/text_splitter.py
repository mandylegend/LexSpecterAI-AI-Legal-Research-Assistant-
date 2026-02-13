import re

def split_text_into_chunks(text):
    pattern = r"\n\d+\.\s"  # Matches section numbers like "1. ", "2. ", etc.
    sections = re.split(pattern, text)
    return [section.strip() for section in sections if len(section.strip()) > 100]  # Filter out sections that are too short



