How to Run
-pip install requests
-python main.py (open the terminal and type this or just press the run button)

## Approach
-Polled API 10 times with 5-second delay
-Collected all events
-Removed duplicates using (roundId, participant)
-Aggregated total scores per participant
-Sorted leaderboard in descending order
-Computed final total score
-Submitted result via API

## Result
Leaderboard:
George: 795
Hannah: 750
Ivan: 745

Total Score: 2290

Note:
Due to API instability, validation response did not always include `isCorrect`, but results were consistent across multiple runs.


