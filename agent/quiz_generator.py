import tempfile
import os
import subprocess
from typing import Dict, Any
from utils.constants import QUIZ_PROMPT

class QuizGenerator:
    def generate_quiz(self, text: str) -> Dict[str, Any]:
        """
        Generates quiz questions by invoking the Gemini CLI.
        """
        print("QuizGenerator: Invoking Gemini CLI for quiz generation...")

        # Replace {{document_text}} in the prompt template
        final_quiz_prompt = QUIZ_PROMPT.replace("{{document_text}}", text)
        
        # Create a temporary file to pass the combined prompt to the Gemini CLI
        with tempfile.NamedTemporaryFile(mode='w+', delete=False, encoding='utf-8') as temp_file:
            temp_file.write(final_quiz_prompt)
            temp_file_path = temp_file.name

        try:
            # Construct the Gemini CLI command
            # Using --model=flash-2 as specified in GEMINI.md
            command = [
                "gemini", "prompt", "--model=flash-2",
                f"--file={temp_file_path}"
            ]

            # Execute the command
            process = subprocess.run(command, capture_output=True, text=True, check=True, encoding='utf-8')

            quiz_output = process.stdout.strip()
            
            # For simplicity, we'll return the raw output from Gemini CLI.
            # In a full implementation, this output would be parsed into a structured format.
            return {"raw_quiz_output": quiz_output, "type": "gemini_generated"}

        except subprocess.CalledProcessError as e:
            print(f"Error calling Gemini CLI for quiz generation: {e}")
            print(f"Stdout: {e.stdout}")
            print(f"Stderr: {e.stderr}")
            return {"error": f"Could not generate quiz. {e.stderr}"}
        except FileNotFoundError:
            return {"error": "'gemini' CLI command not found. Please ensure Gemini CLI is installed and in your PATH."}
        finally:
            # Clean up the temporary file
            if os.path.exists(temp_file_path):
                os.remove(temp_file_path)

if __name__ == "__main__":
    quiz_generator = QuizGenerator()
    sample_text = "The solar system consists of the Sun and everything bound to it by gravity, including the eight planets, dwarf planets, dozens of moons, and millions of asteroids, comets, and meteoroids. The four inner, terrestrial planets are Mercury, Venus, Earth, and Mars. The four outer planets are gas giants Jupiter and Saturn and ice giants Uranus and Neptune."
    print("Attempting to generate quiz (this requires Gemini CLI to be installed and configured)...")
    quiz = quiz_generator.generate_quiz(sample_text)
    print(f"\nGenerated Quiz:\n{quiz.get('raw_quiz_output', quiz)}")
