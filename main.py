import os
import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")
ADMIN_ID = 7585104702
BINANCE_ID = "1039892409"
GROUP_LINK = "https://t.me/+mQ5V7aC3V1A0Y2U0"
CHANNEL_LINK = "https://t.me/binibazar"

PRODUCTS = {
    "netflix": ("Netflix 1 Month - 200 TK", 200),
    "spotify": ("Spotify 1 Month - 150 TK", 150),
    "prime": ("Prime Video 1 Month - 180 TK", 180),
    "disney": ("Disney+ 1 Month - 220 TK", 220),
    "capcut": ("CapCut Pro 1 Month - 120 TK", 120),
    "canva": ("Canva Pro 1 Month - 100 TK", 100),
    "youtube": ("YouTube Premium 1 Month - 160 TK", 160),
    "chatgpt": ("ChatGPT Plus 1 Month - 350 TK", 350),
}

def main_menu():
    keyboard = [
        [InlineKeyboardButton("🛍️ Shop", callback_data="shop")],
        [InlineKeyboardButton("💰 Deposit", callback_data="deposit")],
        [InlineKeyboardButton("💳 Balance", callback_data="balance")],
        [InlineKeyboardButton("👥 Group", callback_data="group")],
        [InlineKeyboardButton("📢 Channel", callback_data="channel")],
        [InlineKeyboardButton("🆘 Support", callback_data="support")],
    ]
    return InlineKeyboardMarkup(keyboard)

def back_menu():
    keyboard = [[InlineKeyboardButton("⬅️ Back", callback_data="back")]]
    return InlineKeyboardMarkup(keyboard)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Welcome to Bini Bazar! Ki kinte chao?", reply_markup=main_menu())

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data
    if data == "shop":
        keyboard = []
        for key, (name, price) in PRODUCTS.items():
            keyboard.append([InlineKeyboardButton(name, callback_data=f"buy_{key}")])
        keyboard.append([InlineKeyboardButton("⬅️ Back", callback_data="back")])
        await query.edit_message_text("Shop - Ekta select koro:", reply_markup=InlineKeyboardMarkup(keyboard))
    elif data == "deposit":
        text = "Deposit koro: Binance ID: " + BINANCE_ID + " - Tarpor screenshot admin ke pathao."
        await query.edit_message_text(text, reply_markup=back_menu())
    elif data == "balance":
        await query.edit_message_text("Tomar Balance: 0 TK", reply_markup=back_menu())
    elif data == "group":
        await query.edit_message_text("Amader Group: " + GROUP_LINK, reply_markup=back_menu())
    elif data == "channel":
        await query.edit_message_text("Amader Channel: " + CHANNEL_LINK, reply_markup=back_menu())
    elif data == "support":
        await query.edit_message_text("Support er jonno admin ke msg dao.", reply_markup=back_menu())
    elif data == "back":
        await query.edit_message_text("Welcome to Bini Bazar! Ki kinte chao?", reply_markup=main_menu())
    elif data.startswith("buy_"):
        key = data.replace("buy_", "")
        name, price = PRODUCTS[key]
        text = "Tumi select korso: " + name + " - Order korte admin ke msg dao."
        await query.edit_message_text(text, reply_markup=back_menu())

def main():
    asyncio.set_event_loop(asyncio.new_event_loop())
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    app.run_polling()

if __name__ == "__main__":
    main()
