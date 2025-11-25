
Project Overview

A professional AI-powered agent that summarizes PDF documents and generates quizzes from them.
The system uses OpenAgents SDK for agent orchestration, Streamlit for UI, PyPDF for PDF text extraction, Gemini CLI for LLM responses.

This tool is suitable for:
✔ Students
✔ Teachers
✔ Researchers
✔ Anyone who wants fast document understanding

Core Features
A. PDF Summarizer

User uploads a PDF file.
PyPDF extracts clean text from all pages.
The agent uses Gemini (via Gemini CLI) to generate an optimized, meaningful summary.
UI displays the summary in a neat card/container view (Streamlit).

B. Quiz Generator

After summarization, user clicks Create Quiz.

The agent re-reads the original PDF text (not the summary) for higher accuracy and generates:

Multiple-choice questions (MCQs) Quiz questions are rendered cleanly in Streamlit.

Tech Stack

Python Version: Python 3.13

Agent Framework: OpenAgents SDK

UI Framework: Streamlit

Document Parsing: PyPDF

Package Manager: UV / pip

Project Structure

├── app.py                        # Main Streamlit UI
├── agent/
│   ├── pdf_agent.py              # OpenAgents-based agent logic
│   ├── summarizer.py             # Uses Gemini to summarize extracted text
│   └── quiz_generator.py         # Generates MCQs & mixed quizzes
├── utils/
│   ├── pdf_reader.py             # PyPDF text extraction
│   ├── cleaning.py               # Optional text cleanup helpers
│   └── constants.py              # Model settings, prompt templates
├
├
└── assets/
    └── sample_pdfs/              # Test documents

Agent Workflow
1. Upload PDF

User selects PDF via Streamlit file uploader.
File is passed to PyPDF extractor.
Cleaned text is forwarded to the agent.

2. Summarization Phase

OpenAgents loads tools from Context7 MCP.
Agent calls Gemini CLI with summary prompt.
Summary returns and is shown in a styled Streamlit card.

3. Quiz Generation Phase

User clicks Create Quiz.
Agent loads original PDF text.
Gemini CLI generates:

MCQs

Short answers

Fill-in-the-blanks

Quiz appears in Streamlit.

UI Style (Streamlit)

Possible components:

st.container for summary card

st.expander for quiz sections

st.columns() for layout

Custom CSS (optional)

Prompts (Example)
Summary Prompt
You are an academic summarization agent.
Summarize the following PDF text concisely and clearly:
{{document_text}}

Quiz Prompt
Generate 8–12 quiz questions from the PDF text.
Include:
- Multiple choice questions
- 2–3 short answer questions
- 1 fill-in-the-blank

Return clean, numbered questions.
Document text:
{{document_text}}

CLI / Terminal Helpers (Optional)

Even though Streamlit is the main UI, Gemini CLI is used internally:

gemini prompt --model=flash-2 --file="cleaned_pdf.txt"

Key Integration Rules

Always extract text with PyPDF before calling Gemini.

Never generate quizzes from summaries—use original PDF text.

Use OpenAgents SDK for routing between tools.

Context7 MCP acts as tool provider.

Example Streamlit Flow
User Sees:

Upload PDF →

“Extracting Text…” →

“Summary Ready!” →

Button: Generate Quiz →

“Quiz Ready!”


