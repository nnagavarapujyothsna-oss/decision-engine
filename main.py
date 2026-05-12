# main.py

from decision_engine import decide_next_action

evaluation = {
    "correctness": 9,
    "depth": 7
}

question_count = 3
state = "TECHNICAL"

result = decide_next_action(
    evaluation,
    question_count,
    state
)

print(result)