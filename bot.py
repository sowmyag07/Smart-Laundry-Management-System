
import sqlite3
from dotenv import load_dotenv
from groq import AsyncGroq

from telegram import (
    Update,
    ReplyKeyboardMarkup,
    ReplyKeyboardRemove
)

from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

# --------------------------------
# 1. LOAD ENVIRONMENT VARIABLES
# --------------------------------

load_dotenv()

BOT_TOKEN = __import__("os").getenv("BOT_TOKEN")
GROQ_API_KEY = __import__("os").getenv("GROQ_API_KEY")

client = AsyncGroq(api_key=GROQ_API_KEY)


# --------------------------------
# 2. DATABASE SETUP
# --------------------------------

def create_database():

    conn = sqlite3.connect("laundry.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bookings (
            booking_id INTEGER PRIMARY KEY AUTOINCREMENT,
            telegram_user_id INTEGER,
            customer_name TEXT,
            phone TEXT,
            booking_mode TEXT,
            services TEXT,
            weight REAL,
            address TEXT,
            preferred_datetime TEXT,
            status TEXT
        )
    """)

    conn.commit()
    conn.close()


create_database()


# --------------------------------
# 3. AI SYSTEM PROMPT
# --------------------------------

SYSTEM_PROMPT = """
You are a friendly Smart Laundry Assistant.

You help customers with:
- Regular washing
- Wash and fold
- Dry cleaning
- Delicate garment care
- Laundry booking information
- General customer support

Be polite, helpful and simple.

Do not invent prices, delivery timings,
or laundry service availability.

If a customer wants to book laundry,
ask them to use the /book command.
"""


# --------------------------------
# 4. START COMMAND
# --------------------------------

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    context.user_data["history"] = []

    await update.message.reply_text(
        "Welcome to Smart Laundry Assistant! 🧺\n\n"
        "I can help you with laundry services and bookings.\n\n"
        "Available commands:\n"
        "/book - Book a laundry service\n"
        "/mybookings - View your bookings\n"
        "/reset - Reset conversation memory"
    )


# --------------------------------
# 5. RESET COMMAND
# --------------------------------

async def reset(update: Update, context: ContextTypes.DEFAULT_TYPE):

    context.user_data["history"] = []

    await update.message.reply_text(
        "Your conversation memory has been reset! 🔄"
    )


# --------------------------------
# 6. BOOKING COMMAND
# --------------------------------

async def start_booking(update: Update, context: ContextTypes.DEFAULT_TYPE):

    context.user_data["booking"] = {}
    context.user_data["booking_step"] = "mode"

    keyboard = [
        ["Pickup & Delivery"],
        ["Store Drop-off"]
    ]

    await update.message.reply_text(
        "Welcome to Smart Laundry Booking! 🧺\n\n"
        "How would you like to give us your laundry?",
        reply_markup=ReplyKeyboardMarkup(
            keyboard,
            resize_keyboard=True
        )
    )


# --------------------------------
# 7. SAVE BOOKING IN DATABASE
# --------------------------------

def save_booking(user_id, booking):

    conn = sqlite3.connect("laundry.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO bookings (
            telegram_user_id,
            customer_name,
            phone,
            booking_mode,
            services,
            weight,
            address,
            preferred_datetime,
            status
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        user_id,
        booking["name"],
        booking["phone"],
        booking["mode"],
        ", ".join(booking["services"]),
        booking["weight"],
        booking.get("address", "Not applicable"),
        booking["date"],
        "Booking Request Received"
    ))

    booking_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return booking_id


# --------------------------------
# 8. GET CUSTOMER BOOKINGS
# --------------------------------

def get_user_bookings(user_id):

    conn = sqlite3.connect("laundry.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT booking_id, booking_mode, services,
               weight, preferred_datetime, status
        FROM bookings
        WHERE telegram_user_id = ?
        ORDER BY booking_id DESC
    """, (user_id,))

    bookings = cursor.fetchall()

    conn.close()

    return bookings


# --------------------------------
# 9. MY BOOKINGS COMMAND
# --------------------------------

async def my_bookings(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user_id = update.effective_user.id

    bookings = get_user_bookings(user_id)

    if not bookings:

        await update.message.reply_text(
            "You don't have any saved bookings yet. 🧺\n\n"
            "Use /book to create your first booking."
        )
        return

    message = "🧺 YOUR PREVIOUS BOOKINGS\n\n"

    for booking in bookings:

        booking_id, mode, services, weight, date, status = booking

        message += (
            f"Booking ID: #{booking_id}\n"
            f"Method: {mode}\n"
            f"Services: {services}\n"
            f"Weight: {weight} kg\n"
            f"Date & Time: {date}\n"
            f"Status: {status}\n"
            "----------------------\n"
        )

    await update.message.reply_text(message)


# --------------------------------
# 10. HANDLE CUSTOMER MESSAGES
# --------------------------------

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user_message = update.message.text.strip()

    user_id = update.effective_user.id

    print("MESSAGE received from:", user_id, user_message)

    booking = context.user_data.get("booking", {})
    step = context.user_data.get("booking_step")


    # STEP 1: BOOKING METHOD

    if step == "mode":

        if user_message not in [
            "Pickup & Delivery",
            "Store Drop-off"
        ]:

            await update.message.reply_text(
                "Please select Pickup & Delivery or Store Drop-off."
            )
            return

        booking["mode"] = user_message
        booking["services"] = []

        context.user_data["booking_step"] = "services"

        keyboard = [
            ["Regular Wash", "Wash & Fold"],
            ["Dry Cleaning", "Delicate Garment Care"],
            ["Done"]
        ]

        await update.message.reply_text(
            "Which laundry services do you need? 🧺\n\n"
            "You can select multiple services.\n"
            "Press Done when finished.",
            reply_markup=ReplyKeyboardMarkup(
                keyboard,
                resize_keyboard=True
            )
        )
        return


    # STEP 2: SELECT SERVICES

    if step == "services":

        available_services = [
            "Regular Wash",
            "Wash & Fold",
            "Dry Cleaning",
            "Delicate Garment Care"
        ]

        if user_message == "Done":

            if not booking["services"]:

                await update.message.reply_text(
                    "Please select at least one service."
                )
                return

            context.user_data["booking_step"] = "weight"

            await update.message.reply_text(
                "How many kilograms of clothes do you have?\n"
                "Example: 5 kg",
                reply_markup=ReplyKeyboardRemove()
            )
            return

        if user_message in available_services:

            if user_message not in booking["services"]:
                booking["services"].append(user_message)

            await update.message.reply_text(
                f"Added: {user_message} ✅\n\n"
                "Select another service or press Done."
            )

        else:

            await update.message.reply_text(
                "Please select a service using the buttons."
            )

        return


    # STEP 3: WEIGHT

    if step == "weight":

        try:

            weight = float(
                user_message.lower().replace("kg", "").strip()
            )

            if weight <= 0:
                raise ValueError

            booking["weight"] = weight

            context.user_data["booking_step"] = "name"

            await update.message.reply_text(
                "Please enter your full name."
            )

        except ValueError:

            await update.message.reply_text(
                "Please enter a valid weight. Example: 5 kg"
            )

        return


    # STEP 4: CUSTOMER NAME

    if step == "name":

        if len(user_message) < 2:

            await update.message.reply_text(
                "Please enter a valid name."
            )
            return

        booking["name"] = user_message

        context.user_data["booking_step"] = "phone"

        await update.message.reply_text(
            "Please enter your phone number."
        )

        return


    # STEP 5: PHONE NUMBER

    if step == "phone":

        digits = "".join(
            character for character in user_message
            if character.isdigit()
        )

        if not 7 <= len(digits) <= 15:

            await update.message.reply_text(
                "Please enter a valid phone number."
            )
            return

        booking["phone"] = user_message

        if booking["mode"] == "Pickup & Delivery":

            context.user_data["booking_step"] = "address"

            await update.message.reply_text(
                "Please enter your complete pickup address."
            )

        else:

            context.user_data["booking_step"] = "date"

            await update.message.reply_text(
                "Please enter your preferred store drop-off date and time.\n"
                "Example: 10 December, 11 AM"
            )

        return


    # STEP 6: ADDRESS

    if step == "address":

        if len(user_message) < 5:

            await update.message.reply_text(
                "Please enter a more complete address."
            )
            return

        booking["address"] = user_message

        context.user_data["booking_step"] = "date"

        await update.message.reply_text(
            "Please enter your preferred pickup date and time.\n"
            "Example: 10 December, 11 AM"
        )

        return


    # STEP 7: DATE AND TIME

    if step == "date":

        if len(user_message) < 4:

            await update.message.reply_text(
                "Please enter a valid date and time."
            )
            return

        booking["date"] = user_message

        context.user_data["booking_step"] = "confirmation"

        address_text = booking.get(
            "address",
            "Not applicable (Store Drop-off)"
        )

        summary = (
            "🧺 YOUR LAUNDRY BOOKING SUMMARY\n\n"
            f"Name: {booking['name']}\n"
            f"Phone: {booking['phone']}\n"
            f"Booking Method: {booking['mode']}\n"
            f"Services: {', '.join(booking['services'])}\n"
            f"Weight: {booking['weight']} kg\n"
            f"Address: {address_text}\n"
            f"Preferred Date & Time: {booking['date']}\n\n"
            "Please review your details."
        )

        keyboard = [
            ["Confirm Details"],
            ["Cancel Booking"]
        ]

        await update.message.reply_text(
            summary,
            reply_markup=ReplyKeyboardMarkup(
                keyboard,
                resize_keyboard=True
            )
        )

        return


    # STEP 8: CONFIRMATION

    if step == "confirmation":

        if user_message == "Confirm Details":

            booking_id = save_booking(user_id, booking)

            context.user_data["booking_step"] = None
            context.user_data["booking"] = {}

            await update.message.reply_text(
                "🎉 Your laundry booking request has been saved!\n\n"
                f"Booking ID: #{booking_id}\n"
                "Status: Booking Request Received\n\n"
                "Keep your Booking ID for future reference.\n"
                "Thank you for choosing Smart Laundry! 🧺",
                reply_markup=ReplyKeyboardRemove()
            )

        elif user_message == "Cancel Booking":

            context.user_data["booking_step"] = None
            context.user_data["booking"] = {}

            await update.message.reply_text(
                "Your booking has been cancelled. ❌\n\n"
                "Use /book to start again.",
                reply_markup=ReplyKeyboardRemove()
            )

        else:

            await update.message.reply_text(
                "Please select Confirm Details or Cancel Booking."
            )

        return


    # STEP 9: NORMAL AI CHAT

    history = context.user_data.setdefault("history", [])

    history.append({
        "role": "user",
        "content": user_message
    })

    try:

        response = await client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                *history
            ]
        )

        ai_reply = response.choices[0].message.content

        history.append({
            "role": "assistant",
            "content": ai_reply
        })

        context.user_data["history"] = history[-10:]

        await update.message.reply_text(ai_reply)

    except Exception as error:

        print("Groq Error:", error)

        await update.message.reply_text(
            "Sorry! Something went wrong. Please try again."
        )


# --------------------------------
# 11. MAIN FUNCTION
# --------------------------------

def main():

    import os

    if not BOT_TOKEN or not GROQ_API_KEY:

        raise ValueError(
            "BOT_TOKEN or GROQ_API_KEY is missing from .env"
        )

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("reset", reset))
    app.add_handler(CommandHandler("book", start_booking))
    app.add_handler(CommandHandler("mybookings", my_bookings))

    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            handle_message
        )
    )

    print("Smart Laundry Telegram Bot is running...")

    app.run_polling()


# --------------------------------
# 12. RUN THE BOT
# --------------------------------

if __name__ == "__main__":
    main()
