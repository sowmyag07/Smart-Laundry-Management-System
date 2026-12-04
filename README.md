# 🧺 Smart Laundry Management System

An AI-powered laundry booking assistant built using Python, Telegram Bot API, Groq AI and SQLite.

## 📌 Project Overview

The Smart Laundry Management System is designed to simplify laundry service interactions through an AI-powered Telegram chatbot.

Customers can communicate with the bot, explore laundry services, submit booking requests and retrieve their previous bookings.

## ✨ Features

- AI-powered customer support using Groq AI.
- Telegram chatbot interface.
- Pickup & Delivery booking.
- Store Drop-off booking.
- Multiple laundry service selection.
- Customer information collection.
- Automatic unique Booking ID generation.
- Permanent booking storage using SQLite.
- Customer-specific booking history.
- Conversation memory for individual users.

## 🛠️ Technologies Used

- Python
- Telegram Bot API
- Groq AI
- SQLite
- python-telegram-bot
- python-dotenv

## 📂 Project Structure

```text
Smart-Laundry-Management-System/
│
├── bot.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env
├── laundry.db
└── venv/
```

Note: `.env`, `laundry.db` and `venv/` are excluded from GitHub for security and privacy.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd Smart-Laundry-Management-System
```

### 3. Create a virtual environment

```bash
py -m venv venv
```

### 4. Activate the virtual environment (Windows)

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
py -m pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file in the project folder:

```env
BOT_TOKEN=your_telegram_bot_token
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholders with your own credentials. Never upload this file to GitHub.

### 7. Run the application

```bash
py bot.py
```

## 🤖 Telegram Bot Commands

| Command | Description |
|---|---|
| `/start` | Start the chatbot |
| `/book` | Create a laundry booking |
| `/mybookings` | View previous bookings |
| `/reset` | Reset conversation memory |

## 🚀 Future Enhancements

- Admin dashboard.
- Laundry order tracking.
- Booking cancellation.
- Automated price calculation.
- Payment integration.
- Improved booking management.

## 👩‍💻 Project Status

Working prototype with AI customer support, booking workflows and SQLite-based booking history.