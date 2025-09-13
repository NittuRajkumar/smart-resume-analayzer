import io, re
from pdfminer.high_level import extract_text_to_fp

EMAIL_RE = re.compile(r"([a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+)")
PHONE_RE = re.compile(r"(\+?\d[\d\s().-]{6,}\d)")

def extract_text_from_pdf_bytes(file_bytes: bytes) -> str:
    output_string = io.StringIO()
    with io.BytesIO(file_bytes) as fp:
        try:
            extract_text_to_fp(fp, output_string, laparams=None)
            return output_string.getvalue()
        except Exception:
            try:
                return file_bytes.decode("utf-8", errors="ignore")
            except Exception:
                return ""

def first_match(regex, text):
    m = regex.search(text or "")
    return m.group(0).strip() if m else None

def guess_name_from_text(text):
    # heuristic: first non-empty line with two+ words and not containing email/phone
    for line in (text or "").splitlines():
        s = line.strip()
        if not s:
            continue
        if len(s.split()) >= 2 and len(s) < 80 and 'resume' not in s.lower():
            if EMAIL_RE.search(s) or PHONE_RE.search(s):
                continue
            return s
    return None
