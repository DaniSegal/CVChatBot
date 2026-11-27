"""
The chat application: a Gradio window in Hebrew that talks to OpenAI.

Same structure as twin/app.py in the course:
- chat(message, history) builds the messages and calls the model.
- At the bottom, gr.ChatInterface shows the chat in the browser.

Part A: only the Actor writes the answer.
The Critic (Part B) and the retry loop (Part C) will be added later.

Run with:  python app.py
"""

from dotenv import load_dotenv
from openai import OpenAI
import gradio as gr

from context import ACTOR_SYSTEM_PROMPT

load_dotenv(override=True)

ACTOR_MODEL_NAME = "gpt-5.4-mini"

openai = OpenAI()


def build_actor_messages(message: str, history: list) -> list:
    """
    Build the full list of messages for the Actor:
    the system prompt, then the conversation so far, then the new question.
    """
    messages = [{"role": "system", "content": ACTOR_SYSTEM_PROMPT}]

    # Gradio keeps extra fields in the history. We copy only the role and the text.
    for old_message in history:
        messages.append({"role": old_message["role"], "content": old_message["content"]})

    messages.append({"role": "user", "content": message})
    return messages


def ask_actor(messages: list) -> str:
    """Send the messages to the model and return the text of its answer."""
    response = openai.chat.completions.create(model=ACTOR_MODEL_NAME, messages=messages)
    return response.choices[0].message.content


def chat(message: str, history: list) -> str:
    """Called by Gradio for every new question. Returns the answer to show in the chat."""
    messages = build_actor_messages(message, history)
    answer = ask_actor(messages)
    return answer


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
