# Input Data
api_usage = {
    "user1": [10, 20, 30, 50, 55, 58],
    "user2": [15, 70],
    "user3": [5, 10, 15, 20, 25, 30, 35]
}

report = {}

# Check each user
for user, timestamps in api_usage.items():

    blocked = False
    violation_window = None

    # Sliding Window
    for i in range(len(timestamps)):
        for j in range(i + 5, len(timestamps)):

            # More than 5 requests in 60 seconds
            if timestamps[j] - timestamps[i] <= 60:
                blocked = True
                violation_window = (
                    timestamps[i],
                    timestamps[j]
                )
                break

        if blocked:
            break

    # Store result
    report[user] = {
        "total_requests": len(timestamps),
        "blocked": blocked,
        "first_violation_window": violation_window
    }

# Monitoring Summary
print("API Rate Limiting Report\n")

for user, info in report.items():
    print(f"User: {user}")
    print(f"Total Requests: {info['total_requests']}")
    print(f"Blocked: {info['blocked']}")
    print(f"First Violation Window: {info['first_violation_window']}")
    print("-" * 40)