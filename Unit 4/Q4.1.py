# NAME : RATI RAJ
# ERP ID : RU-25-11134
# UNIT : 04
# QUESTION NO : 4.1

from datetime import datetime
from collections import Counter
import re

# ------------------------------------------------
# STEP 1: Generate sample server.log file
# ------------------------------------------------

sample_logs = [
    "2026-12-19 09:00:01 INFO Server started successfully",
    "2026-12-19 09:01:15 INFO User login successful",
    "2026-12-19 09:02:20 WARNING High memory usage detected",
    "2026-12-19 09:03:10 ERROR Database connection failed",
    "2026-12-19 09:04:30 INFO Database connection restored",
    "2026-12-19 09:05:45 INFO User logout successful",
    "2026-12-19 09:06:12 WARNING CPU usage is high",
    "2026-12-19 09:07:25 ERROR File not found",
    "2026-12-19 09:08:40 INFO File uploaded successfully",
    "2026-12-19 09:09:55 INFO Server health check passed",
    "2026-12-19 09:10:10 WARNING Disk space running low",
    "2026-12-19 09:11:20 ERROR Authentication failed",
    "2026-12-19 09:12:35 INFO User login successful",
    "2026-12-19 09:13:50 INFO Backup completed successfully",
    "2026-12-19 09:14:05 WARNING Network latency detected",
    "2026-12-19 09:15:15 ERROR Database query failed",
    "2026-12-19 09:16:30 INFO Database connection restored",
    "2026-12-19 09:17:45 INFO User logout successful",
    "2026-12-19 09:18:00 WARNING High memory usage detected",
    "2026-12-19 09:19:10 ERROR Server request timeout",
    "2026-12-19 09:20:25 INFO Server health check passed",
    "2026-12-19 09:21:40 INFO New user registered",
    "2026-12-19 09:22:55 WARNING CPU usage is high",
    "2026-12-19 09:23:10 ERROR Authentication failed",
    "2026-12-19 09:24:20 INFO Server stopped successfully"
]

# Write mode: Creates or overwrites server.log
with open("server.log", "w") as file:
    for log in sample_logs:
        file.write(log + "\n")

print("server.log file created successfully!")


# ------------------------------------------------
# STEP 2: Read and analyze server.log
# ------------------------------------------------

total_lines = 0
total_words = 0
total_characters = 0

severity_count = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

all_words = []

# Read mode: Opens the file for reading
with open("server.log", "r") as file:
    for line in file:

        total_lines += 1
        total_characters += len(line)

        words = line.split()
        total_words += len(words)

        # Extract severity level
        for severity in severity_count:
            if severity in words:
                severity_count[severity] += 1
                break

        # Extract message words only
        # Excludes timestamp and severity
        message = " ".join(words[2:])
        message_words = re.findall(r"\b[a-zA-Z]+\b", message.lower())

        all_words.extend(message_words)


# ------------------------------------------------
# STEP 3: Find top 5 frequent words
# ------------------------------------------------

word_frequency = Counter(all_words)

top_words = word_frequency.most_common(5)


# ------------------------------------------------
# STEP 4: Generate formatted report
# ------------------------------------------------

current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

report = []

report.append("=" * 55)
report.append("             SERVER LOG ANALYSIS REPORT")
report.append("=" * 55)

report.append("Report Generated: " + current_time)
report.append("")

report.append("1. GENERAL STATISTICS")
report.append("-" * 55)
report.append("Total Lines      : " + str(total_lines))
report.append("Total Words      : " + str(total_words))
report.append("Total Characters : " + str(total_characters))

report.append("")
report.append("2. SEVERITY LEVEL ANALYSIS")
report.append("-" * 55)

for severity, count in severity_count.items():
    report.append(severity + " : " + str(count))

report.append("")
report.append("3. TOP 5 MOST FREQUENT MESSAGE WORDS")
report.append("-" * 55)

for word, count in top_words:
    report.append(word + " : " + str(count))

report.append("")
report.append("=" * 55)
report.append("              END OF REPORT")
report.append("=" * 55)

# Write mode: Creates or overwrites report.txt
with open("report.txt", "w") as file:
    file.write("\n".join(report))

print("\nReport generated successfully in report.txt!")


# ------------------------------------------------
# STEP 5: Append execution details to audit.txt
# ------------------------------------------------

execution_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# Append mode: Adds new data without deleting old data
with open("audit.txt", "a") as file:
    file.write(
        "Log analysis executed at: "
        + execution_time
        + " | Lines analyzed: "
        + str(total_lines)
        + "\n"
    )

print("Execution details appended to audit.txt!")


# ------------------------------------------------
# STEP 6: Display summary on console
# ------------------------------------------------

print("\n========== ANALYSIS SUMMARY ==========")

print("Total Lines      :", total_lines)
print("Total Words      :", total_words)
print("Total Characters :", total_characters)

print("\nSeverity Counts:")

for severity, count in severity_count.items():
    print(severity, ":", count)

print("\nTop 5 Most Frequent Message Words:")

for word, count in top_words:
    print(word, ":", count)

print("\nAll files generated successfully!")