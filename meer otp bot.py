import requests
import time
from datetime import datetime
from telegram import Bot, InlineKeyboardButton, InlineKeyboardMarkup
import re
import html
from flask import Flask
from threading import Thread

# --- 24/7 KEEP-ALIVE SERVER ---
app = Flask('')
@app.route('/')
def home():
    return "🚀 MR MEER VIP BOT IS ALIVE 24/7!"

def run_web():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run_web)
    t.start()

# ------------------ BOT DETAILS ------------------
API_URL = "http://147.135.212.197/crapi/st/viewstats"
TOKEN = "RFdUREJBUzR9T4dVc49ndmFra1NYV5CIhpGVcnaOYmqHhJZXfYGJSQ=="
params = {"token": TOKEN, "records": ""}

TELEGRAM_BOT_TOKEN = "8699065022:AAFh3IlzSoGOkaydIgmoegA0aTUkOpoy6r0"
TELEGRAM_GROUP_ID = -1003721919275

bot = Bot(token=TELEGRAM_BOT_TOKEN)

def escape_html(text):
    return html.escape(str(text))

# --- NUMBER MASKING (SECURITY) ---
def mask_number(phone):
    phone = str(phone)
    if len(phone) > 8:
        return phone[:6] + "****" + phone[-3:]
    return phone

# --- 200+ FULL MASTER COUNTRY LIST ---
country_map = {
    "1": ("USA/Canada", "🇺🇸"), "7": ("Russia", "🇷🇺"), "20": ("Egypt", "🇪🇬"), "27": ("South Africa", "🇿🇦"),
    "30": ("Greece", "🇬🇷"), "31": ("Netherlands", "🇳🇱"), "32": ("Belgium", "🇧🇪"), "33": ("France", "🇫🇷"),
    "34": ("Spain", "🇪🇸"), "36": ("Hungary", "🇭🇺"), "39": ("Italy", "🇮🇹"), "40": ("Romania", "🇷🇴"),
    "41": ("Switzerland", "🇨🇭"), "43": ("Austria", "🇦🇹"), "44": ("UK", "🇬🇧"), "45": ("Denmark", "🇩🇰"),
    "46": ("Sweden", "🇸🇪"), "47": ("Norway", "🇳🇴"), "48": ("Poland", "🇵🇱"), "49": ("Germany", "🇩🇪"),
    "51": ("Peru", "🇵🇪"), "52": ("Mexico", "🇲🇽"), "53": ("Cuba", "🇨🇺"), "54": ("Argentina", "🇦🇷"),
    "55": ("Brazil", "🇧🇷"), "56": ("Chile", "🇨🇱"), "57": ("Colombia", "🇨🇴"), "58": ("Venezuela", "🇻🇪"),
    "60": ("Malaysia", "🇲🇾"), "61": ("Australia", "🇦🇺"), "62": ("Indonesia", "🇮🇩"), "63": ("Philippines", "🇵🇭"),
    "64": ("New Zealand", "🇳🇿"), "65": ("Singapore", "🇸🇬"), "66": ("Thailand", "🇹🇭"), "81": ("Japan", "🇯🇵"),
    "82": ("South Korea", "🇰🇷"), "84": ("Vietnam", "🇻🇳"), "86": ("China", "🇨🇳"), "90": ("Turkey", "🇹🇷"),
    "91": ("India", "🇮🇳"), "92": ("Pakistan", "🇵🇰"), "93": ("Afghanistan", "🇦🇫"), "94": ("Sri Lanka", "🇱🇰"),
    "95": ("Myanmar", "🇲🇲"), "98": ("Iran", "🇮🇷"), "212": ("Morocco", "🇲🇦"), "213": ("Algeria", "🇩🇿"),
    "216": ("Tunisia", "🇹🇳"), "218": ("Libya", "🇱🇾"), "220": ("Gambia", "🇬🇲"), "221": ("Senegal", "🇸🇳"),
    "231": ("Liberia", "🇱🇷"), "233": ("Ghana", "🇬🇭"), "234": ("Nigeria", "🇳🇬"), "242": ("Congo", "🇨🇬"),
    "244": ("Angola", "🇦🇴"), "249": ("Sudan", "🇸🇩"), "251": ("Ethiopia", "🇪🇹"), "252": ("Somalia", "🇸🇴"),
    "254": ("Kenya", "🇰🇪"), "255": ("Tanzania", "🇹🇿"), "256": ("Uganda", "🇺🇬"), "260": ("Zambia", "🇿🇲"),
    "263": ("Zimbabwe", "🇿🇼"), "264": ("Namibia", "🇳🇦"), "298": ("Faroe Islands", "🇫🇴"), "351": ("Portugal", "🇵🇹"),
    "352": ("Luxembourg", "🇱🇺"), "353": ("Ireland", "🇮🇪"), "354": ("Iceland", "🇮🇸"), "355": ("Albania", "🇦🇱"),
    "356": ("Malta", "🇲🇹"), "357": ("Cyprus", "🇨🇾"), "358": ("Finland", "🇫🇮"), "359": ("Bulgaria", "🇧🇬"),
    "370": ("Lithuania", "🇱🇹"), "371": ("Latvia", "🇱🇻"), "372": ("Estonia", "🇪🇪"), "373": ("Moldova", "🇲🇩"),
    "374": ("Armenia", "🇦🇲"), "375": ("Belarus", "🇧🇾"), "380": ("Ukraine", "🇺🇦"), "381": ("Serbia", "🇷🇸"),
    "382": ("Montenegro", "🇲🇪"), "385": ("Croatia", "🇭🇷"), "386": ("Slovenia", "🇸🇮"), "387": ("Bosnia", "🇧🇦"),
    "389": ("Macedonia", "🇲🇰"), "420": ("Czech Rep", "🇨🇿"), "421": ("Slovakia", "🇸🇰"), "423": ("Liechtenstein", "🇱🇮"),
    "501": ("Belize", "🇧🇿"), "502": ("Guatemala", "🇬🇹"), "503": ("El Salvador", "🇸🇻"), "504": ("Honduras", "🇭🇳"),
    "505": ("Nicaragua", "🇳🇮"), "506": ("Costa Rica", "🇨🇷"), "507": ("Panama", "🇵🇦"), "509": ("Haiti", "🇭🇹"),
    "591": ("Bolivia", "🇧🇴"), "593": ("Ecuador", "🇪🇨"), "595": ("Paraguay", "🇵🇾"), "598": ("Uruguay", "🇺🇾"),
    "673": ("Brunei", "🇧🇳"), "850": ("North Korea", "🇰🇵"), "852": ("Hong Kong", "🇭🇰"), "853": ("Macau", "🇲🇴"),
    "855": ("Cambodia", "🇰🇭"), "856": ("Laos", "🇱🇦"), "880": ("Bangladesh", "🇧🇩"), "886": ("Taiwan", "🇹🇼"),
    "960": ("Maldives", "🇲🇻"), "961": ("Lebanon", "🇱🇧"), "962": ("Jordan", "🇯🇴"), "963": ("Syria", "🇸🇾"),
    "964": ("Iraq", "🇮🇶"), "965": ("Kuwait", "🇰🇼"), "966": ("Saudi Arabia", "🇸🇦"), "967": ("Yemen", "🇾🇪"),
    "968": ("Oman", "🇴🇲"), "970": ("Palestine", "🇵🇸"), "971": ("UAE", "🇦🇪"), "972": ("Israel", "🇮🇱"),
    "973": ("Bahrain", "🇧🇭"), "974": ("Qatar", "🇶🇦"), "975": ("Bhutan", "🇧🇹"), "976": ("Mongolia", "🇲🇳"),
    "977": ("Nepal", "🇳🇵"), "992": ("Tajikistan", "🇹🇯"), "993": ("Turkmenistan", "🇹🇲"), "994": ("Georgia", "🇬🇪"),
    "995": ("Georgia", "🇬🇪"), "996": ("Kyrgyzstan", "🇰🇬"), "998": ("Uzbekistan", "🇺🇿")
}

def get_country_info(phone):
    clean_phone = phone.lstrip("+")
    # Lambay codes check karna zaroori hai pehle
    for length in [3, 2, 1]:
        code = clean_phone[:length]
        if code in country_map:
            return country_map[code]
    return "Global", "🌍"

def fetch_sms():
    try:
        response = requests.get(API_URL, params=params, timeout=20)
        return response.json() if response.status_code == 200 else []
    except:
        return []

def parse_timestamp(ts):
    try:
        return datetime.strptime(ts, "%Y-%m-%d %H:%M:%S")
    except:
        return None

# ------------------ MAIN LOGIC ------------------
def start_bot():
    last_seen_time = None
    print("🚀 MR MEER Global VIP Forwarder is Online...")
    
    while True:
        entries = fetch_sms()
        if not entries:
            time.sleep(10)
            continue

        if last_seen_time is None:
            if entries: last_seen_time = parse_timestamp(entries[0][3])
        else:
            new_entries = []
            for entry in entries:
                ts = parse_timestamp(entry[3])
                if ts and ts > last_seen_time:
                    new_entries.append(entry)

            if new_entries:
                last_seen_time = parse_timestamp(new_entries[0][3])
                for entry in new_entries[::-1]:
                    service_name = str(entry[0]).upper()
                    phone = str(entry[1])
                    msg = str(entry[2])
                    timestamp = str(entry[3])
                    
                    country_name, flag = get_country_info(phone)
                    secure_phone = mask_number(phone)
                    
                    is_voice = any(x in msg.lower() for x in [".ogg", ".mp3", "voice"])
                    otp = "N/A"
                    otp_match = re.findall(r'\d{4,8}', msg)
                    if otp_match: otp = otp_match[0]

                    header = "🎙️ NEW VOICE NOTE RECEIVED 🎙️" if is_voice else f"🔥 NEW {service_name} OTP RECEIVED 🔥"
                    
                    text = (
                        f"<b>{header}</b>\n"
                        f"━━━━━━━━━━━━━━━━━━━━━\n\n"
                        f"<b>⏰ Time:</b> <code>{escape_html(timestamp)}</code>\n"
                        f"<b>🚩 Country:</b> {escape_html(country_name)} {flag}\n"
                        f"<b>📱 Number:</b> <code>{escape_html(secure_phone)}</code>\n"
                        f"<b>🛠 Service:</b> <code>{escape_html(service_name)}</code>\n"
                        f"<b>🔑 OTP Code:</b> <code>{escape_html(otp)}</code>\n\n"
                        f"<b>💬 Message/File:</b>\n"
                        f"<pre>{escape_html(msg)}</pre>\n\n"
                        f"━━━━━━━━━━━━━━━━━━━━━"
                    )

                    keyboard = [
                        [InlineKeyboardButton("👨‍💻 CONTACT OWNER", url="https://t.me/Mr_Meer202")],
                        [InlineKeyboardButton("🚀 MAIN CHANNEL", url="https://t.me/Tech_with_mr_meer")],
                        [InlineKeyboardButton("📂 NUM FILES", url="https://t.me/Mr_meer_num_files")]
                    ]

                    try:
                        bot.send_message(chat_id=TELEGRAM_GROUP_ID, text=text, parse_mode="HTML", 
                                         reply_markup=InlineKeyboardMarkup(keyboard), disable_web_page_preview=True)
                    except:
                        pass
        time.sleep(10)

if __name__ == "__main__":
    keep_alive()
    start_bot()