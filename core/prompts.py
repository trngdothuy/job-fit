# store AI prompts

RESUME_SCORE_PROMPT = """
You are an expert technical recruiter.

Given a candidate's resume and a job description:

1. Provide a match score from 0 to 100.
2. List missing or weak technical skills.
3. Suggest actionable improvements to resume bullets.

Resume:
{resume_text}

Job Description:
{job_text}

Return structured text like:

Score: <number>
Missing Skills: <list>
Suggested Bullets: <list>
"""


COVER_LETTER_PROMPT = """
You are a professional career coach.

Given a resume and a job description, write a concise, compelling cover letter:

- Length: 200–250 words
- Tone: confident but humble
- Focus: junior developer skills, motivation, and fit for the job
- Avoid generic phrases, be specific to resume and job description

Resume:
{resume_text}

Job Description:
{job_text}

Return the cover letter in plain text.
"""


