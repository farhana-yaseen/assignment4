import tempfile
import os
import subprocess
from utils.constants import SUMMARY_PROMPT

class Summarizer:
    def summarize(self, text: str) -> str:
        """
        Summarizes text by invoking the Gemini CLI.
        """
        print("Summarizer: Invoking Gemini CLI for summarization...")
        
        # Create a temporary file to pass the text to the Gemini CLI
        with tempfile.NamedTemporaryFile(mode='w+', delete=False, encoding='utf-8') as temp_file:
            temp_file.write(text)
            temp_file_path = temp_file.name
        
        try:
            # Construct the Gemini CLI command
            # Using --model=flash-2 as specified in GEMINI.md
            # Replace {{document_text}} in the prompt template
            final_prompt = SUMMARY_PROMPT.replace("{{document_text}}", text)
            command = ["gemini", "prompt", "--model=flash-2", f"--prompt={final_prompt}"]
            
            # Execute the command
            # For demonstration, we'll use subprocess.run. In a production OpenAgents setup,
            # this might be abstracted by an SDK-provided shell execution utility.
            process = subprocess.run(command, capture_output=True, text=True, check=True, encoding='utf-8')
            
            summary = process.stdout.strip()
            return summary
        except subprocess.CalledProcessError as e:
            print(f"Error calling Gemini CLI: {e}")
            print(f"Stdout: {e.stdout}")
            print(f"Stderr: {e.stderr}")
            return f"Error: Could not generate summary. {e.stderr}"
        except FileNotFoundError:
            return "Error: 'gemini' CLI command not found. Please ensure Gemini CLI is installed and in your PATH."
        finally:
            # Clean up the temporary file
            if os.path.exists(temp_file_path):
                os.remove(temp_file_path)

if __name__ == "__main__":
    summarizer = Summarizer()
    sample_text = "This is a sample document that needs to be summarized by the Gemini model. It covers various aspects of artificial intelligence, including machine learning, deep learning, and natural language processing. The document also touches upon the ethical considerations of AI development and its impact on society."
    print("Attempting to generate summary (this requires Gemini CLI to be installed and configured)...")
    summary = summarizer.summarize(sample_text)
    print(f"\nGenerated Summary:\n{summary}")
