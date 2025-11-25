# agent/pdf_agent.py

from typing import Dict, Any
from agent.summarizer import Summarizer
from agent.quiz_generator import QuizGenerator

# Assuming OpenAgents SDK provides a base Agent class,
# but here we're directly integrating our tools.
class OpenAgentsAgent:
    def __init__(self, summarizer_tool: Summarizer, quiz_generator_tool: QuizGenerator):
        self.summarizer_tool = summarizer_tool
        self.quiz_generator_tool = quiz_generator_tool

    async def summarize_pdf(self, document_text: str) -> str:
        """
        Summarizes text using the concrete Summarizer tool.
        """
        print("Agent: Requesting summarization...")
        summary = self.summarizer_tool.summarize(document_text)
        return summary

    async def generate_quiz(self, document_text: str) -> Dict[str, Any]:
        """
        Generates quiz questions using the concrete QuizGenerator tool.
        """
        print("Agent: Requesting quiz generation...")
        quiz_data = self.quiz_generator_tool.generate_quiz(document_text)
        return quiz_data

# Example usage (for demonstration, typically would be in app.py or a main runner)
async def main():
    summarizer_instance = Summarizer()
    quiz_generator_instance = QuizGenerator()
    
    agent = OpenAgentsAgent(summarizer_instance, quiz_generator_instance)
    
    sample_text = (
        "This is a long document about various topics, which needs to be summarized and have quizzes generated from it. "
        "It talks about AI, machine learning, and natural language processing. "
        "Artificial intelligence (AI) is intelligence—perceiving, synthesizing, and inferring information—demonstrated by machines, "
        "as opposed to intelligence displayed by animals or humans. "
        "Machine learning (ML) is a field of study in artificial intelligence concerned with the development and study of statistical "
        "algorithms that can learn from data and generalize to unseen data, and thus perform tasks without explicit programming. "
        "Natural language processing (NLP) is a subfield of linguistics, computer science, and artificial intelligence concerned "
        "with the interactions between computers and human (natural) languages, in particular how to program computers to process and "
        "analyze large amounts of natural language data."
    )

    print("\n--- Starting Summarization ---")
    summary = await agent.summarize_pdf(sample_text)
    print(f"\nSummary Result:\n{summary}")

    print("\n--- Starting Quiz Generation ---")
    quiz = await agent.generate_quiz(sample_text)
    print(f"\nQuiz Result:\n{quiz.get('raw_quiz_output', quiz)}")

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
