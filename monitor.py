import subprocess 
import requests

error_count = {}

BOT_TOKEN = "8850336075:AAG0n6mNP6dhl09g2XaPZvozfFBzmmZpirE"
CHAT_ID = "1173612449"

process = subprocess.Popen(  
    ["journalctl", "-f"],
    stdout=subprocess.PIPE, 
    text=True 
)

for line in process.stdout:  

    if "ERROR" in line:

        parts = line.split("ERROR")

        if len(parts) > 1:

            error = "ERROR" + parts[1].strip()

            if error in error_count: 
                error_count[error] += 1
            else:
                 error_count[error] = 1

            print ("\nALERT:", error)
            print ("Count:", error_count[error])

            message = f"HI BHAVESH {error}\nCount: {error_count[error]}"

            url= f"https://api.telegram.org./bot{BOT_TOKEN}/sendMessage"

            data = {"chat_id": CHAT_ID,
                    "text": message
            }

            if error_count[error] >= 3:

               requests.post(url, data=data)

               print ("Telegram Alert Sent!")
