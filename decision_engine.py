# decision_engine.py

from rules import *

def decide_next_action(evaluation, question_count, state):

    correctness = evaluation["correctness"]
    depth = evaluation["depth"]

    # Rule 1: End interview if max questions reached
    if question_count >= MAX_QUESTIONS:
        return {
            "next_action": "end_interview",
            "difficulty_adjustment": "none",
            "reason": "Maximum questions reached"
        }

    # Rule 2: High correctness → increase difficulty
    if correctness >= HIGH_SCORE:
        return {
            "next_action": "ask_new_question",
            "difficulty_adjustment": "increase",
            "reason": "Candidate performing well"
        }

    # Rule 3: Low depth → ask follow-up
    if depth < LOW_DEPTH:
        return {
            "next_action": "follow_up",
            "difficulty_adjustment": "none",
            "reason": "Answer lacks depth"
        }

    # Rule 4: Poor correctness → reduce difficulty
    if correctness <= LOW_SCORE:
        return {
            "next_action": "change_topic",
            "difficulty_adjustment": "decrease",
            "reason": "Candidate struggling"
        }

    # Default fallback rule
    return {
        "next_action": "ask_new_question",
        "difficulty_adjustment": "none",
        "reason": "Normal progression"
    }