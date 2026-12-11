import random
import urllib.parse
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = "PASTE_YOUR_BOT_TOKEN_HERE"

PROMPTS = [
    {
        "theme": "Nature",
        "subtopic": "Flowers",
        "subject": "A magnolia branch in a glass vase",
        "palette": "Dusty pink, burgundy, sage green and light grey",
        "difficulty": "Medium",
        "time": "30 minutes"
    },
    {
        "theme": "Everyday Life",
        "subtopic": "Cosy moments",
        "subject": "A cup of tea next to an open book",
        "palette": "Cream, muted lavender, cool brown and grey",
        "difficulty": "Easy",
        "time": "20 minutes"
    },
    {
        "theme": "Architecture",
        "subtopic": "European streets",
        "subject": "A little café with flowers by the entrance",
        "palette": "Terracotta, dusty blue, olive green and cream",
        "difficulty": "Medium",
        "time": "40 minutes"
    },
    {
        "theme": "Food",
        "subtopic": "Fruit",
        "subject": "A bowl of pears and grapes",
        "palette": "Sage green, burgundy, pale yellow and grey",
        "difficulty": "Easy",
        "time": "25 minutes"
    },
    {
        "theme": "Animals",
        "subtopic": "Birds",
        "subject": "A small bird sitting on a branch",
        "palette": "Muted blue, warm grey, olive and cream",
        "difficulty": "Medium",
        "time": "30 minutes"
    },
    {
        "theme": "Interiors",
        "subtopic": "Reading corners",
        "subject": "An armchair with a blanket and a floor lamp",
        "palette": "Cool brown, dusty rose, dark green and beige",
        "difficulty": "Medium",
        "time": "40 minutes"
    }
]

MENU = [
    ["🎲 Random Sketch"],
    ["🔍 Find References"],
    ["⏰ Practice Reminder"],
    ["📔 My Progress"]
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = ReplyKeyboardMarkup(MENU, resize_keyboard=True)
    await update.message.reply_text(
        "Welcome to Sketch Companion! ✏️\n\n"
        "Your little creative space. Ready to draw?",
        reply_markup=keyboard
    )

async def random_sketch(update: Update, context: ContextTypes.DEFAULT_TYPE):
    prompt = random.choice(PROMPTS)
    context.user_data["last_prompt"] = prompt

    message = (
        "✨ YOUR SKETCH CHALLENGE ✨\n\n"
        f"Theme: {prompt['theme']}\n"
        f"Subtopic: {prompt['subtopic']}\n"
        f"Subject: {prompt['subject']}\n"
        f"Colour palette: {prompt['palette']}\n"
        f"Difficulty: {prompt['difficulty']}\n"
        f"Time: {prompt['time']}\n\n"
        "Enjoy your creative time! 🎨"
    )

    await update.message.reply_text(message)

async def find_references(update: Update, context: ContextTypes.DEFAULT_TYPE):
    prompt = context.user_data.get("last_prompt")

    if not prompt:
        await update.message.reply_text("Get a sketch challenge first!")
        return

    query = urllib.parse.quote(
        prompt["subject"] + " traditional illustration photography reference"
    )
    url = f"https://www.pinterest.com/search/pins/?q={query}"

    await update.message.reply_text(
        f"Find inspiration for your sketch here:\n{url}"
    )

async def menu_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "🎲 Random Sketch":
        await random_sketch(update, context)
    elif text == "🔍 Find References":
        await find_references(update, context)
    elif text == "⏰ Practice Reminder":
        await update.message.reply_text(
            "Practice reminders are coming soon! ✏️"
        )
    elif text == "📔 My Progress":
        await update.message.reply_text(
            "Your drawing progress tracker is coming soon! 🌱"
        )

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, menu_handler))
    print("Sketch Companion is running!")
    app.run_polling()

if __name__ == "__main__":
    main()
