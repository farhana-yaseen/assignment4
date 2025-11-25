# Model settings
GEMINI_MODEL = "flash-2" # Or any other appropriate Gemini model

# Prompt Templates
SUMMARY_PROMPT = """
You are an academic summarization agent.
Summarize the following PDF text concisely and clearly:
{{document_text}}
"""

QUIZ_PROMPT = """
Generate 8–12 quiz questions from the PDF text.
Include:
- Multiple choice questions
- 2–3 short answer questions
- 1 fill-in-the-blank

Return clean, numbered questions.
Document text:
{{document_text}}
"""
