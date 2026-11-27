"""
The look of the chat page (CSS), kept in one place.

Same idea as twin/styles.py in the course: app.py passes CSS to launch(css=CSS).

Design rules, taken from the chat sites of Claude, ChatGPT and Gemini:
- One narrow column in the middle of the page. Lines of text stay short and easy to read,
  instead of stretching across the whole screen.
- A clear header: photo, name, role.
- The visitor's messages in a soft bubble. The answers as plain text, without a box.
- Comfortable text size and line spacing.
"""

CSS = """
/* ---------- Page: one centered column ---------- */
footer { display: none !important; }

.gradio-container {
  width: 100% !important;          /* without this, the column shrinks to the width of its text */
  max-width: 760px !important;
  margin: 0 auto !important;
  padding: 24px 16px 32px !important;
}

/* ---------- Header: photo + name + role ---------- */
.profile-header {
  display: flex;
  align-items: center;
  gap: 16px;
  direction: rtl;
  padding: 8px 4px 20px;
  border-bottom: 1px solid var(--border-color-primary);
}
.profile-header img {
  width: 72px;
  height: 72px;
  border-radius: 50%;
  object-fit: cover;
  flex-shrink: 0;
}
.profile-header .name {
  font-size: 24px;
  font-weight: 700;
  line-height: 1.2;
}
.profile-header .role {
  font-size: 15px;
  color: var(--body-text-color-subdued);
  direction: ltr;
  text-align: right;
}
.profile-header .intro {
  font-size: 15px;
  margin-top: 6px;
}

/* ---------- Chat window: no frame, like a page of text ---------- */
/* (Class names below were checked in the browser, Gradio 6.14.) */
#chat-window,
#chat-window .bubble-wrap {
  border: none !important;
  background: transparent !important;
  box-shadow: none !important;
}

/* ---------- Messages: readable text ---------- */
#chat-window .message {
  font-size: 16px !important;
  line-height: 1.7 !important;
}

/* Gradio puts a .message inside a .message. Only the outer one gets a style. */
#chat-window .message .message {
  background: transparent !important;
  border: none !important;
  padding: 0 !important;
  max-width: none !important;
}

/* The visitor's message: a soft bubble, not wider than most of the column.
   The width limit is on the row: on the bubble itself it made short questions wrap. */
#chat-window .user-row {
  max-width: 80% !important;
}
#chat-window .message.user {
  background: var(--background-fill-secondary) !important;
  border: none !important;
  border-radius: 18px !important;
  padding: 10px 16px !important;
  max-width: 100% !important;
}

/* The photo next to an answer: on the right, where Hebrew text starts */
#chat-window .bot-row {
  flex-direction: row-reverse !important;
}

/* The answer: plain text, no bubble */
#chat-window .message.bot {
  background: transparent !important;
  border: none !important;
  box-shadow: none !important;
  padding: 4px !important;
}

/* ---------- Input box: rounded, like the big chat sites ---------- */
#question-box textarea {
  font-size: 16px !important;
  border-radius: 16px !important;
  padding: 12px 16px !important;
}

/* ---------- Mobile ---------- */
@media (max-width: 640px) {
  .profile-header img { width: 56px; height: 56px; }
  .profile-header .name { font-size: 20px; }
}
"""
