"""
The chat application: a Gradio page in Hebrew.

Same structure as twin/app.py in the course:
- chat(message, history) is called by Gradio for every new question.
- At the bottom, the page is built and launched. The design (CSS) is in styles.py.

chat() only passes the question to the generate - evaluate - revise loop (answer_loop.py),
and returns what the user should see. The chat shows only user messages and final answers.
Drafts and feedback are saved separately in logs/execution_log.json.

Run with:  python app.py
"""

import base64
import os

import gradio as gr

from answer_loop import answer_question
from styles import CSS

PROJECT_FOLDER = os.path.dirname(os.path.abspath(__file__))
PHOTO_FILE = os.path.join(PROJECT_FOLDER, "assets", "profile_photo.jpg")

# The texts of the page.
PAGE_TITLE = "Daniel Segal"
NAME = "דניאל סגל"
ROLE = "Technical Product Manager @ Commcrete"
INTRO = "שאלו אותי על ניסיון, פרויקטים וכישורים."
QUESTION_PLACEHOLDER = "שאלו כאן..."
EXAMPLES = [
    "מה התפקיד שלך היום?",
    "מה עשית לפני Commcrete?",
    "על אילו פרויקטים עבדת?",
]


def chat(message: str, history: list) -> str:
    """Called by Gradio for every new question. Returns the text to show in the chat."""
    return answer_question(message, history)


def read_photo_for_html(file_path: str) -> str:
    """Return the photo as text that an <img> tag can show directly (a base64 data URL)."""
    with open(file_path, "rb") as file:
        encoded = base64.b64encode(file.read()).decode("ascii")
    return f"data:image/jpeg;base64,{encoded}"


def build_header_html() -> str:
    """The header at the top of the page: photo (if the file exists), name, role, one line of intro."""
    photo_html = ""
    if os.path.exists(PHOTO_FILE):
        photo_html = f'<img src="{read_photo_for_html(PHOTO_FILE)}" alt="{NAME}">'

    return f"""
<div class="profile-header">
  {photo_html}
  <div>
    <div class="name">{NAME}</div>
    <div class="role">{ROLE}</div>
    <div class="intro">{INTRO}</div>
  </div>
</div>
"""


def build_chat_page() -> gr.Blocks:
    """Build the page: the header, and under it the chat."""
    # The photo also appears next to every answer, if the file exists.
    answer_avatar = None
    if os.path.exists(PHOTO_FILE):
        answer_avatar = PHOTO_FILE

    with gr.Blocks(title=PAGE_TITLE) as page:
        gr.HTML(build_header_html())
        gr.ChatInterface(
            chat,
            chatbot=gr.Chatbot(
                elem_id="chat-window",
                rtl=True,
                show_label=False,
                height="60vh",
                avatar_images=(None, answer_avatar),
            ),
            textbox=gr.Textbox(
                elem_id="question-box",
                placeholder=QUESTION_PLACEHOLDER,
                rtl=True,
                show_label=False,
            ),
            examples=EXAMPLES,
        )
    return page


if __name__ == "__main__":
    build_chat_page().launch(css=CSS, inbrowser=True)
