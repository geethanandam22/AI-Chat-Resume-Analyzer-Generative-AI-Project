import re

def extract_ats_score(text):
    """
    Extract ATS Score from AI response.
    Example: ATS Score: 82/100
    """

    match = re.search(r'(\d+)\s*/\s*100', text)

    if match:
        return int(match.group(1))

    return 0