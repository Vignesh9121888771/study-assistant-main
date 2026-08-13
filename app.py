import os
import gradio as gr
from google import genai

API_KEY = os.environ.get("GEMINI_API_KEY")
if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY environment variable is not set.")

client = genai.Client(api_key=API_KEY)
MODEL = "gemini-3.6-flash"

def ask_gemini(prompt):
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )
        return response.text
    except Exception as e:
        return f"Gemini API Error: {str(e)}"

def study_assistant(topic, mode, user_question):
    if not topic.strip():
        return "Please enter a study topic."

    if mode == "Explain":
        prompt = f"""
You are an AI study tutor.
Explain this topic to a college student: {topic}
Include:
1. Simple definition
2. Core concept
3. How it works
4. Important points
5. Real-world example
6. Simple analogy
7. Quick revision points
Use simple language.
"""
    elif mode == "Summarize":
        prompt = f"""
Create concise study notes for: {topic}
Include definition, important concepts, key points, formulas if applicable,
real-world applications, common mistakes, and quick revision points.
"""
    elif mode == "Example":
        prompt = f"""
Teach the topic "{topic}" using:
1. Beginner example
2. Technical example
3. Real-world example
4. Step-by-step explanation
"""
    elif mode == "Quiz":
        prompt = f"""
Create a 5-question mini quiz about {topic}.
Give the questions first, then provide an answer key and short explanations.
"""
    elif mode == "Ask Question":
        if not user_question.strip():
            return "Please ask a question."
        prompt = f"""
You are an AI tutor.
The student is studying: {topic}
Student's question: {user_question}
Explain the answer clearly and use examples where useful.
If it involves programming, include a small code example.
"""
    else:
        return "Invalid learning mode selected."

    return ask_gemini(prompt)

with gr.Blocks(theme=gr.themes.Soft(), title="AI Study Assistant") as app:
    gr.Markdown("""
# 🎓 AI Interactive Study Assistant

Learn topics, summarize concepts, explore examples, generate quizzes, and ask Gemini questions.
""")

    study_topic = gr.Textbox(
        label="📚 Study Topic",
        placeholder="Example: Neural Networks"
    )

    mode = gr.Dropdown(
        ["Explain", "Summarize", "Example", "Quiz", "Ask Question"],
        value="Explain",
        label="🎯 Learning Mode"
    )

    user_question = gr.Textbox(
        label="❓ Your Question",
        placeholder="Ask your question here...",
        lines=4
    )

    ask = gr.Button("🤖 Ask Gemini", variant="primary")
    study_output = gr.Markdown()

    ask.click(
        study_assistant,
        [study_topic, mode, user_question],
        study_output
    )

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "10000"))
    app.launch(server_name="0.0.0.0", server_port=port)
