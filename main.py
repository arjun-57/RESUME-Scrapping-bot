<<<<<<< HEAD
import requests
import time

BASE_URL = "https://devapigw.vidalhealthtpa.com/srm-quiz-task"
REG_NO = "RA2311047010209"

all_events = []

for poll in range(10):
    print(f"Fetching poll {poll}...")
    
    response = requests.get(
        f"{BASE_URL}/quiz/messages",
        params={"regNo": REG_NO, "poll": poll}
    )
    
    data = response.json()
    
    events = data.get("events", [])
    all_events.extend(events)
    
    
    if poll < 9:
        time.sleep(5)

unique_events = {}


for event in all_events:
    key = (event["roundId"], event["participant"])
    
    if key not in unique_events:
        unique_events[key] = event["score"]

scores = {}

for (roundId, participant), score in unique_events.items():
    if participant not in scores:
        scores[participant] = 0
    
    scores[participant] += score

leaderboard = []

for participant, total in scores.items():
    leaderboard.append({
        "participant": participant,
        "totalScore": total
    })

leaderboard.sort(key=lambda x: x["totalScore"], reverse=True)

total_score = sum(scores.values())

print("\nLeaderboard:")
print(leaderboard)

print("\nTotal Score:", total_score)

submit_payload = {
    "regNo": REG_NO,
    "leaderboard": leaderboard
}

response = requests.post(
    f"{BASE_URL}/quiz/submit",
    json=submit_payload
)

print("\nSubmission Response:")
=======
import requests
import time

BASE_URL = "https://devapigw.vidalhealthtpa.com/srm-quiz-task"
REG_NO = "RA2311047010209"

all_events = []

for poll in range(10):
    print(f"Fetching poll {poll}...")
    
    response = requests.get(
        f"{BASE_URL}/quiz/messages",
        params={"regNo": REG_NO, "poll": poll}
    )
    
    data = response.json()
    
    events = data.get("events", [])
    all_events.extend(events)
    
    
    if poll < 9:
        time.sleep(5)

unique_events = {}


for event in all_events:
    key = (event["roundId"], event["participant"])
    
    if key not in unique_events:
        unique_events[key] = event["score"]

scores = {}

for (roundId, participant), score in unique_events.items():
    if participant not in scores:
        scores[participant] = 0
    
    scores[participant] += score

leaderboard = []

for participant, total in scores.items():
    leaderboard.append({
        "participant": participant,
        "totalScore": total
    })

leaderboard.sort(key=lambda x: x["totalScore"], reverse=True)

total_score = sum(scores.values())

print("\nLeaderboard:")
print(leaderboard)

print("\nTotal Score:", total_score)

submit_payload = {
    "regNo": REG_NO,
    "leaderboard": leaderboard
}

response = requests.post(
    f"{BASE_URL}/quiz/submit",
    json=submit_payload
)

print("\nSubmission Response:")
>>>>>>> d90bedc95fa8eb9abbcfb6fe84da4082bcf50688
print(response.json())