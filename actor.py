"""
The Actor: the model call that writes the answer.

Part A: the first answer, built from the background files, the history and the question.
Part C: a corrected answer. After the Critic rejected an answer, the Actor also gets
        the rejected answer and the Critic feedback, and must use them to fix the answer.

If the model call fails, we raise ActorError. This is a technical error.
"""

from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

from context import ACTOR_SYSTEM_PROMPT
from prompts import build_revision_text

load_dotenv(override=True)

ACTOR_MODEL_NAME = "gpt-5.4-mini"

openai = OpenAI()


class ActorError(Exception):
    """A technical error: the Actor model call failed, so there is no answer."""


def build_actor_messages(question: str, history: list, rejected_answer=None, feedback=None) -> list:
    """
    Build the full list of messages for the Actor:
    the system prompt, then the conversation so far, then the new question.
    On a revision (rejected_answer is given), the revision text is added to the system prompt.
    """
    system_prompt = ACTOR_SYSTEM_PROMPT
    if rejected_answer is not None:
        system_prompt = system_prompt + "\n\n" + build_revision_text(rejected_answer, feedback)

    messages = [{"role": "system", "content": system_prompt}]
    for old_message in history:
        messages.append(old_message)
    messages.append({"role": "user", "content": question})
    return messages


def ask_actor(question: str, history: list, rejected_answer=None, feedback=None) -> str:
    """
    Return a candidate answer from the model.
    First attempt: call with question and history only.
    Revision: also pass the rejected answer and the Critic feedback.
    Raises ActorError if no answer could be created.
    """
    messages = build_actor_messages(question, history, rejected_answer, feedback)

    try:
        response = openai.chat.completions.create(model=ACTOR_MODEL_NAME, messages=messages)
    except OpenAIError as error:
        raise ActorError(f"The call to the Actor model failed: {error}")

    answer = response.choices[0].message.content
    if not answer:
        raise ActorError("The Actor model returned an empty answer.")
    return answer
