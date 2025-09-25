🎂 Birthday Wisher – Python Automation Project

This project automatically sends a personalized birthday email if today matches someone’s birthday from a CSV file.

🚀 Two Implementations

✅ Instructor’s Version

Uses datetime to get today’s (month, day) tuple.

Reads birthdays.csv into a dictionary using pandas.iterrows().

Selects a random template by picking a numbered file (letter_1.txt, letter_2.txt, letter_3.txt).

Reads and replaces [NAME] with the person’s actual name.

Sends email via SMTP (requires email/password + provider SMTP settings).

✅ Custom Version (Mine)

Uses pathlib to glob all letter_*.txt files dynamically, no need to hardcode file numbers.

Reads all templates at once into memory.

Picks a random template with random.choice().

Handles case-sensitive keys ("name" vs "Name", "email" vs "Email") to match the CSV.

Replaced placeholder [NAME] with .replace("[NAME]", name) after debugging.

CSV dictionary uses .to_dict() for flexibility.

📘 What I Learned

Beyond just syntax, I clarified several core concepts:

iterrows() in pandas – how it lets us loop through DataFrame rows as (index, row) pairs, and when to prefer dictionary comprehension for quick lookups.

Dictionary as lookup table – using (month, day) tuples as keys made the birthday check trivial (if today in birthdays_dict).

Pathlib vs manual file paths – globbing templates with Path.glob is more flexible and readable than manual indexing.

String replacement pitfalls – ensuring [NAME] placeholder matches exactly, case-sensitive.

Datetime basics – difference between .weekday() vs .month/.day for correct use cases.

SMTP workflow – connecting, starting TLS, logging in, and sending with correct subject/body format.

Debugging with AI – I initially tripped over case sensitivity (Month vs month), dictionary keys, and tuple creation. AI guidance helped me pinpoint conceptual misunderstandings (like dict access vs variable mismatch) rather than just "fixing the syntax."

⚡ Next Steps

Add error handling (e.g., missing email or incorrect CSV format).

Use environment variables instead of storing email/password in plain text.

Extend to multiple birthday messages per day.

🔥 This repo is both a working automation project and a record of the learning journey, debugging process, and deeper understanding of Python fundamentals.