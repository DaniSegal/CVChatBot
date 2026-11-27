"""
The chat application: a Gradio window in Hebrew.

Same structure as twin/app.py in the course:
- chat(message, history) is called by Gradio for every new question.
- At the bottom, gr.ChatInterface shows the chat in the browser.

chat() only passes the question to the generate - evaluate - revise loop (answer_loop.py),
and returns what the user should see. The chat shows only user messages and final answers.
Drafts and feedback are saved separately in logs/execution_log.json.

Run with:  python app.py
"""

import gradio as gr

from answer_loop import answer_question


def chat(message: str, history: list) -> str:
    """Called by Gradio for every new question. Returns the text to show in the chat."""
    return answer_question(message, history)


if __name__ == "__main__":
    gr.ChatInterface(
        chat,
        title="צ׳אט אישי - דניאל סגל",
        description="שאלו אותי על הלימודים, הניסיון, המיומנויות והפרויקטים שלי",
        examples=[
            "ספר לי על עצמך",
            "מה אתה עושה היום בעבודה?",
            "על אילו פרויקטים עבדת?",
        ],
        chatbot=gr.Chatbot(rtl=True, show_label=False),
        textbox=gr.Textbox(placeholder="כתבו שאלה...", rtl=True),
    ).launch(inbrowser=True)
