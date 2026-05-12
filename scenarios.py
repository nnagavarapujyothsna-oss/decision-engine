# scenarios.py

test_cases = [

    {
        "evaluation": {
            "correctness": 9,
            "depth": 8
        },
        "expected": "increase difficulty"
    },

    {
        "evaluation": {
            "correctness": 5,
            "depth": 3
        },
        "expected": "follow up"
    },

    {
        "evaluation": {
            "correctness": 2,
            "depth": 4
        },
        "expected": "decrease difficulty"
    }
]

print(test_cases)