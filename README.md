# Interview Decision Engine

## Objective
Dynamic interview flow control system.

## Features
- Difficulty adjustment
- Follow-up generation
- Topic switching
- Interview termination

## Rules
1. High correctness → increase difficulty
2. Low depth → follow-up
3. Poor answers → decrease difficulty
4. Max questions → end interview

## Edge Cases
- Invalid scores
- Borderline answers
- Infinite loop prevention