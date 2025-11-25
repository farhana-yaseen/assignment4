import streamlit as st
import asyncio
from io import BytesIO

# Import local modules
from utils.pdf_reader import extract_text_from_pdf
from agent.summarizer import Summarizer
from agent.quiz_generator import QuizGenerator
from agent.pdf_agent import OpenAgentsAgent

st.set_page_config(layout="wide")

@st.cache_resource
def get_agent():
    """Initializes and caches the OpenAgentsAgent."""
    summarizer_instance = Summarizer()
    quiz_generator_instance = QuizGenerator()
    return OpenAgentsAgent(summarizer_instance, quiz_generator_instance)

async def main():
    st.title("PDF AI Assistant")

    agent = get_agent()

    st.sidebar.header("Upload your PDF")
    uploaded_file = st.sidebar.file_uploader("Choose a PDF file", type="pdf")

    if uploaded_file:
        st.sidebar.success("PDF uploaded successfully!")
        
        # Store uploaded file in session state to avoid re-reading on every rerun
        if "pdf_file" not in st.session_state or st.session_state.pdf_file != uploaded_file:
            st.session_state.pdf_file = uploaded_file
            st.session_state.extracted_text = None # Reset extracted text
            st.session_state.summary = None      # Reset summary
            st.session_state.quiz = None         # Reset quiz

        # Extract text if not already extracted
        if st.session_state.extracted_text is None:
            with st.spinner("Extracting text from PDF..."):
                # Use BytesIO to pass the uploaded file to PyPDF
                pdf_bytes = BytesIO(uploaded_file.getvalue())
                st.session_state.extracted_text = extract_text_from_pdf(pdf_bytes)
                st.toast("Text extraction complete!")

        if st.session_state.extracted_text:
            st.subheader("Document Summary")
            if st.session_state.summary is None:
                with st.spinner("Generating summary..."):
                    st.session_state.summary = await agent.summarize_pdf(st.session_state.extracted_text)
                    st.toast("Summary generated!")
            
            st.markdown(st.session_state.summary)

            st.markdown("---") # Separator

            if st.button("Generate Quiz"):
                st.subheader("Quiz Questions")
                if st.session_state.quiz is None:
                    with st.spinner("Generating quiz..."):
                        quiz_data = await agent.generate_quiz(st.session_state.extracted_text)
                        st.session_state.quiz = quiz_data.get("raw_quiz_output", "Error generating quiz.")
                        st.toast("Quiz generated!")
                
                st.markdown(st.session_state.quiz)
        else:
            st.error("Could not extract text from the PDF. Please try another file.")

    else:
        st.info("Please upload a PDF file to get started.")
        st.session_state.clear() # Clear session state when no file is uploaded

if __name__ == "__main__":
    asyncio.run(main())
