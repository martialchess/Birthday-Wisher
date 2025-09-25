from pathlib import Path
import datetime as dt
import smtplib
import random
import pandas as pd

my_email = "youremail@gmail.com"
password = "yourpassword"

# Load all letter templates
letter_templates = list(Path("letter_templates").glob("letter_*.txt"))
template_texts = [t.read_text() for t in letter_templates]

# Load birthdays CSV into dictionary
df = pd.read_csv("birthdays.csv")
birthdays_dict = {
    (row["month"], row["day"]): row.to_dict()
    for _, row in df.iterrows()
}

# Get today's date
now = dt.datetime.now()
today = (now.month, now.day)

# If today matches a birthday, send email
if today in birthdays_dict:
    letter = random.choice(template_texts)
    birthday_person = birthdays_dict[today]
    name = birthday_person["name"]       # ✅ case-sensitive
    email = birthday_person["email"]     # ✅ case-sensitive
    personalized_letter = letter.replace("[NAME]", name)  # ✅ match your template

    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(
            from_addr=my_email,
            to_addrs=email,
            msg=f"Subject:Happy Birthday!\n\n{personalized_letter}"
        )
