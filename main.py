import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = 123456789
BINANCE_PAY_ID = "TOMAR_BINANCE_PAY_ID"

PRODUCTS = {
    "canva": ("Canva Pro - 1 Month", 2),
    "capcut": ("CapCut Pro - 1 Month", 3),
    "netflix": ("Netflix - 1 Month", 5),
    "youtube": ("YouTube Premium - 1 Month", 4),
}

balance = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🛒 Shop", callback_data="shop")],
        [InlineKeyboardButton("💰 Balance", callback_data="balance")],
        [InlineKeyboardButton("💳 Deposit", callback_data="deposit")],
    ]
    await update.message.reply_text(
        "👋 Welcome to Premium Shop!\n\nCanva, CapCut, Netflix, YouTube Premium pawa jabe ekhane.\nDeposit koro Binance Pay diye.",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    uid = q.from_user.id
    bal = balance.get(uid, 0)

    if q.data == "shop":
        kb = []
        for key, (name, price) in PRODUCTS.items():
            kb.append([InlineKeyboardButton(f"{name} - {price} USDT", callback_data=f"buy_{key}")])
        kb.append([InlineKeyboardButton("⬅ Back", callback_data="back")])
        await q.edit_message_text("🛒 Shop - Product select koro:", reply_markup=InlineKeyboardMarkup(kb))

    elif q.data == "balance":
        await q.edit_message_text(f"💰 Tomar Balance: {bal} USDT", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅ Back", callback_data="back")]]))

    elif q.data == "deposit":
        await q.edit_message_text(
            f"💳 Deposit koro:\n\n1. Binance Pay ID
