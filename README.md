# Fairfax Donor Monitor Bot 🤖

A simple, lightweight Python Telegram bot designed to continuously monitor the donor count on the Fairfax Cryobank search page. If the number of available donors increases, the bot instantly sends a Telegram notification directly to your phone.

---

## ✨ Features

- **Continuous Monitoring:** Automatically scrapes the search page at a configurable interval (default: every 15 minutes).
- **Smart Alerts:** Only sends a notification when the donor count *increases*.
- **In-Memory Tracking:** Efficiently stores the baseline count in memory without needing to read/write to local text files.
- **Resilient:** Includes error handling for network timeouts and connection drops.
- **Easy Deployment:** Extremely lightweight, allowing it to run 24/7 on free cloud tiers (like Oracle Cloud Always Free).

---

## 🚀 Setup & Installation

### 1. Prerequisites
You will need Python 3 installed on your machine.

### 2. Install Dependencies
Navigate to the project directory and install the required Python libraries using the `requirements.txt` file:

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables
You must set up your Telegram credentials before running the bot. Create a file named exactly `.env` in the root folder of the project, and add the following lines:

```env
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
TELEGRAM_CHAT_ID=your_chat_id_here
CHECK_INTERVAL_SECONDS=900
```
*(Note: 900 seconds = 15 minutes. Adjust this value to check more or less frequently).*

---

## 💻 Usage

### Running Locally (For Testing)
To run the bot in your terminal and watch its live output:
```bash
python bot.py
```

### Running on a Cloud Server (24/7 Deployment)
If you are deploying this to a Linux VPS (like Oracle Cloud, DigitalOcean, or AWS) and want it to run continuously in the background even after you close your SSH connection, use `nohup`:

```bash
nohup python3 bot.py > bot.log 2>&1 &
```
*To check the bot's status at any time while it runs in the background, you can read the live log file:*
```bash
tail -f bot.log
```

---

## 📂 Project Structure

- `bot.py` - The main application file that handles the scheduling loop and Telegram API messaging.
- `get_donor_count.py` - A utility module containing the web scraping logic used to fetch the exact number from the website.
- `requirements.txt` - A list of essential Python packages (`requests`, `python-dotenv`).
- `.env` - *(User Created)* The hidden configuration vault for your private keys.
