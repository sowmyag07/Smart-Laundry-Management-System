
# 🧺 Smart Laundry Management System

An AI-powered Telegram chatbot that helps customers interact with a laundry service, ask questions, and submit laundry booking requests.

## 🚀 Project Overview

The Smart Laundry Management System is developed using Python, Telegram Bot API, Groq AI, and SQLite.

Customers can communicate with the bot through Telegram to get assistance and create laundry booking requests.

## ✨ Features

- AI-powered customer support using Groq AI.
- Separate conversation memory for each Telegram user.
- Laundry booking through Telegram.
- Pickup & Delivery and Store Drop-off options.
- Multiple laundry service selections.
- Customer details and weight collection.
- Automatic booking ID generation.
- Permanent booking storage using SQLite.
- View previous bookings using `/mybookings`.
- Reset AI conversation using `/reset`.

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Customer] <--> B[Telegram Bot]
    B <--> C[Python Application - bot.py]
    C <--> D[Groq AI]
    C <--> E[SQLite Database]
    D --> F[AI Customer Support]
    E --> G[Booking Storage and Retrieval]
```

## 📸 Project Screenshots

### 1. Telegram Bot – Welcome and Booking

![Bot Welcome](screenshots/bot-start.png)

### 2. Successful Laundry Booking

![Booking Confirmation](screenshots/booking-confirmation.png)

## 🛠️ Technologies Used

- Python
- Telegram Bot API
- Groq AI
- SQLite
- Python Telegram Bot Library
- Python Dotenv

## 📂 Project Structure

```text
Smart-Laundry-Management-System/
│
├── screenshots/
│   ├── bot-start.png
│   └── booking-confirmation.png
│
├── bot.py
├── README.md
├── requirements.txt
└── .gitignore
```

**Note:** `.env`, `laundry.db`, and `venv/` are local files and are excluded from GitHub using `.gitignore`.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sowmyag07/Smart-Laundry-Management-System.git
```

### 2. Open the project folder

```bash
cd Smart-Laundry-Management-System
```

### 3. Create a virtual environment

```bash
py -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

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

Replace the placeholder values with your own credentials. Never publish this file.

### 7. Run the bot

```bash
py bot.py
```

## 🤖 Telegram Bot Commands

| Command | Description |
|---|---|
| `/start` | Start the laundry bot |
| `/book` | Create a laundry booking |
| `/mybookings` | View previous bookings |
| `/reset` | Reset AI conversation history |

## 💡 Future Enhancements

- Admin dashboard for managing bookings.
- Booking status updates.
- Laundry order tracking.
- Online payment integration.
- Automated pickup and delivery scheduling.
- Advanced AI-powered customer assistance.

## 👩‍💻 Project Status

**Working Prototype**

The current prototype supports AI-based customer interactions, laundry booking requests, and persistent booking history using SQLite.
