import os
import time
import requests
from dotenv import load_dotenv
from get_donor_count import fetch_donor_count

# Load environment variables
load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
INTERVAL = int(os.getenv("CHECK_INTERVAL_SECONDS", 900))  # Default 15 mins

def send_telegram_message(message):
    """Sends a message to the configured Telegram chat."""
    print(f"Sending Telegram notification: {message[:50]}...")
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "Markdown"
    }
    try:
        response = requests.post(url, json=payload, timeout=15)
        print(f"Telegram API response: {response.status_code}")
        response.raise_for_status()
        return True
    except Exception as e:
        print(f"Failed to send Telegram message: {e}")
        return False

def monitor_donors():
    """Main loop to monitor donor count and notify on increase."""
    last_count = None

    print(f"Starting donor monitor (every {INTERVAL/60} minutes)...")
    
    while True:
        print(f"\n[{time.strftime('%Y-%m-%d %H:%M:%S')}] Checking donor count...")
        current_count = fetch_donor_count()
        
        if current_count is not None:
            print(f"Current count: {current_count}")
            
            if last_count is not None:
                if current_count > last_count:
                    diff = current_count - last_count
                    msg = (f"🚀 **New Donors Found!**\n\n"
                           f"The count increased by {diff}.\n"
                           f"**Previous:** {last_count}\n"
                           f"**Current:** {current_count}\n\n"
                           f"[View Search Results](https://fairfaxcryobank.com/search/searchresults.aspx)")
                    if send_telegram_message(msg):
                        print("Notification sent!")
                        
                    last_count = current_count
                elif current_count < last_count:
                    print(f"Count decreased. Updating known base to {current_count}.")
                    last_count = current_count
                else:
                    print("No change in donor count.")
            else:
                # First run initialization
                print(f"Initialized base count at {current_count}.")
                last_count = current_count
                send_telegram_message(f"✅ **Donor Monitor Started**\nInitial donor count: `{current_count}`")
        else:
            print("Failed to fetch donor count. Retrying next cycle.")

        time.sleep(INTERVAL)

if __name__ == "__main__":
    if not TOKEN or not CHAT_ID or "your_bot_token" in TOKEN:
        print("❌ Error: TELEGRAM_BOT_TOKEN or TELEGRAM_CHAT_ID not set correctly in .env file.")
    else:
        try:
            send_telegram_message("🤖 **Bot Startup Test**: Connection verified. Monitoring active.")
            monitor_donors()
        except KeyboardInterrupt:
            print("\nMonitor stopped by user.")
