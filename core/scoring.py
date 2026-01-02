# match logic + missing skills

from core.ai import send_to_ai
from core.prompts import RESUME_SCORE_PROMPT, COVER_LETTER_PROMPT

def analyze_resume(resume_text: str, job_text: str) -> str:
    prompt = RESUME_SCORE_PROMPT.format(
        resume_text = resume_text,
        job_text= job_text
    )
    return send_to_ai(prompt)

def generate_cover_letter(resume_text: str, job_text: str) -> str:
    prompt = COVER_LETTER_PROMPT.format(
        resume_text = resume_text,
        job_text = job_text
    )
    return send_to_ai(prompt)