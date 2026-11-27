"""
The generate - evaluate - revise loop (Part C - "לולאת יצירה הערכה ותיקון").

For every user question, at most 3 attempts (including the first answer):
1. First answer: the Actor gets the question, the background and the history.
2. Evaluation: the Critic checks the answer, and Pydantic validates the result as Evaluation.
3. Approved: is_acceptable is True -> show the answer to the user and stop.
4. Rejected with attempts left: send the rejected answer and the feedback back to the Actor,
   get a corrected answer, and check it again.
5. Attempts used up: the 3rd answer was also rejected -> show a "no approved answer" message.
   The rejected answers stay only in the execution log.
6. Technical error: a model call failed or the evaluation was not valid -> stop and show an error message.

Every new question starts again from attempt 1. The chat history is kept by Gradio.
"""

from actor import ask_actor, ActorError
from critic import ask_critic, CriticError
from execution_log import (
    start_question_record, add_attempt, finish_question_record,
    END_APPROVED, END_ATTEMPTS_EXHAUSTED, END_TECHNICAL_ERROR,
    DECISION_ACCEPTED, DECISION_REJECTED, DECISION_NOT_COMPLETED,
)

MAX_ATTEMPTS = 3

# The messages the user sees when there is no approved answer.
NO_APPROVED_ANSWER_MESSAGE = (
    "לא התקבלה תשובה מאושרת במסגרת מגבלת הניסיונות (3 ניסיונות). "
    "אפשר לנסות לנסח את השאלה אחרת."
)
TECHNICAL_ERROR_MESSAGE = (
    "אירעה שגיאה טכנית, ולכן הטיפול בשאלה הופסק. "
    "הסיבה נשמרה ביומן הביצוע. אפשר לנסות שוב."
)

# These are status messages, not answers about Daniel.
SYSTEM_MESSAGES = [NO_APPROVED_ANSWER_MESSAGE, TECHNICAL_ERROR_MESSAGE]


def clean_history(history: list) -> list:
    """
    Return the history with only the user messages and the approved answers,
    and with only the role and the content of each message (Gradio adds extra fields).
    """
    cleaned = []
    for message in history:
        if message["content"] in SYSTEM_MESSAGES:
            continue
        cleaned.append({"role": message["role"], "content": message["content"]})
    return cleaned


def answer_question(question: str, history: list, scenario_id: str = "chat",
                    test_first_draft=None, critic_function=ask_critic, test_setup=None) -> str:
    """
    Run the loop for one question, save it in the execution log, and return the text to show the user.

    The last 3 parameters are used only by the scenario tests (Part D). The chat never passes them.
    - test_first_draft: a ready answer to use as attempt 1, instead of calling the Actor (scenario 4).
    - critic_function: the function that checks an answer. Normally the real Critic;
      a test can pass a mock Critic instead (scenario 5).
    - test_setup: a short note saved in the log that explains what the test changed.
    """
    history = clean_history(history)
    record = start_question_record(scenario_id, question, test_setup)

    # Empty on the first attempt. After a rejection, they hold the last rejected answer and its feedback.
    rejected_answer = None
    feedback = None

    for attempt_number in range(1, MAX_ATTEMPTS + 1):

        # Step 1 / 4: the Actor writes an answer (a corrected one, if there was a rejection).
        try:
            if attempt_number == 1 and test_first_draft is not None:
                answer = test_first_draft
            else:
                answer = ask_actor(question, history, rejected_answer, feedback)
        except ActorError as error:
            add_attempt(record, attempt_number, None, DECISION_NOT_COMPLETED, None)
            finish_question_record(record, END_TECHNICAL_ERROR, TECHNICAL_ERROR_MESSAGE, str(error))
            return TECHNICAL_ERROR_MESSAGE

        # Step 2: the Critic checks the answer.
        try:
            evaluation = critic_function(question, answer, history)
        except CriticError as error:
            add_attempt(record, attempt_number, answer, DECISION_NOT_COMPLETED, None)
            finish_question_record(record, END_TECHNICAL_ERROR, TECHNICAL_ERROR_MESSAGE, str(error))
            return TECHNICAL_ERROR_MESSAGE

        # Step 3: approved - show the answer and stop.
        if evaluation.is_acceptable:
            add_attempt(record, attempt_number, answer, DECISION_ACCEPTED, evaluation.feedback)
            finish_question_record(record, END_APPROVED, answer)
            return answer

        # Step 4: rejected - keep the answer and the feedback for the next attempt.
        add_attempt(record, attempt_number, answer, DECISION_REJECTED, evaluation.feedback)
        rejected_answer = answer
        feedback = evaluation.feedback

    # Step 5: all the attempts were rejected.
    finish_question_record(record, END_ATTEMPTS_EXHAUSTED, NO_APPROVED_ANSWER_MESSAGE)
    return NO_APPROVED_ANSWER_MESSAGE
