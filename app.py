from flask import Flask, render_template
from datetime import date, timedelta

app = Flask(__name__)

# Ramazon boshi va oxiri (2026-yil)
RAMADAN_START = date(2026, 2, 18)
RAMADAN_END = date(2026, 3, 19)
CREATOR = "Rahmatov Dostonbek"

# O'zbekcha oy nomlari
OY_NOMLARI = {
    "January": "Yanvar", "February": "Fevral", "March": "Mart", "April": "Aprel",
    "May": "May", "June": "Iyun", "July": "Iyul", "August": "Avgust",
    "September": "Sentyabr", "October": "Oktyabr", "November": "Noyabr", "December": "Dekabr"
}

# O'zbekcha hafta kunlari
HAFTA_KUNLARI = {
    "Monday": "Dushanba", "Tuesday": "Seshanba", "Wednesday": "Chorshanba",
    "Thursday": "Payshanba", "Friday": "Juma", "Saturday": "Shanba", "Sunday": "Yakshanba"
}

# FARG‘ONA uchun saharlik va iftorlik vaqtlar (2026-yil)
SAHAR_VAQT = [
    "05:28", "05:27", "05:25", "05:23", "05:21", "05:19", "05:17", "05:15", "05:13", "05:11",
    "05:09", "05:07", "05:05", "05:03", "05:01", "04:59", "04:57", "04:55", "04:53", "04:51",
    "04:49", "04:47", "04:45", "04:43", "04:41", "04:39", "04:37", "04:35", "04:33", "04:31"
]

IFTOR_VAQT = [
    "18:00", "18:02", "18:03", "18:05", "18:06", "18:08", "18:09", "18:11", "18:12", "18:14",
    "18:15", "18:17", "18:18", "18:20", "18:21", "18:23", "18:24", "18:26", "18:27", "18:29",
    "18:30", "18:32", "18:33", "18:35", "18:36", "18:38", "18:39", "18:41", "18:42", "18:44"
]


def build_ramadan_days(start: date, end: date):
    days = []
    current = start
    day_no = 1
    while current <= end:
        oy = OY_NOMLARI[current.strftime("%B")]
        hafta = HAFTA_KUNLARI[current.strftime("%A")]
        days.append({
            "day_no": day_no,
            "kun": f"{current.day} {oy}, {current.year}",
            "hafta": hafta,
            "sahar": SAHAR_VAQT[day_no - 1],
            "iftor": IFTOR_VAQT[day_no - 1],
            "emoji": "🌙" if day_no % 2 == 0 else "✨",
            "special": "🌌 Qadr kechasi" if day_no == 27 else None
        })
        current += timedelta(days=1)
        day_no += 1
    return days


RAMADAN_DAYS = build_ramadan_days(RAMADAN_START, RAMADAN_END)
EID_DATE = RAMADAN_END + timedelta(days=1)


@app.route('/')
def index():
    return render_template('index.html', days=RAMADAN_DAYS, eid=EID_DATE, creator=CREATOR)


if __name__ == "__main__":
    app.run(debug=False)
