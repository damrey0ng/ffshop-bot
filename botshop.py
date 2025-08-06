from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

# Клавиатура
main_menu = ReplyKeyboardMarkup(
    keyboard=[
        ["💸 ЦЕНЫ", "💎 КУПИТЬ АЛМАЗЫ"]
    ],
    resize_keyboard=True
)

# Команда /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Добро пожаловать в магазин пополнения алмазов Free Fire от DAMREYONG!\n\n"
        "Здесь ты можешь быстро и безопасно пополнить свой аккаунт 💎\n\n"
        "Выберите нужный пункт меню ниже:",
        reply_markup=main_menu
    )

# Ответ на кнопку "ЦЕНЫ"
async def show_prices(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💰 Цены на Алмазы и Ваучеры:\n\n"
        "Алмазы:\n"
        "• 100💎 — 90 сом\n"
        "• 341💎 — 250 сом\n"
        "• 572💎 — 470 сом\n"
        "• 1166💎 — 910 сом\n"
        "• 2398💎 — 1845 сом\n"
        "• 6160💎 — 4350 сом\n\n"
        "Ваучеры:\n"
        "• Ваучер на неделю — 160 сом\n"
        "• Ваучер на месяц — 750 сом\n"
        "• Еженедельный Lite ваучер — 45 сом\n"
        "• Booyah premium пропуск — 500 сом\n"
        "• Evo пропуск 7 дней — 90 сом\n"
        "• Evo пропуск 30 дней — 250 сом",
        parse_mode='Markdown'
    )

# Ответ на кнопку "КУПИТЬ АЛМАЗЫ"
async def buy_diamonds(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💎 Чтобы пополнить алмазы в Free Fire — напишите мне в Telegram: @damreyong\n\n"
        "📌 Укажите нужное количество алмазов и ваш ID Free Fire."
    )

# Запуск бота
if __name__ == "__main__":
    app = ApplicationBuilder().token("8485050520:AAHalmgNxqPiZRyIUCSysX1ZVsreRA5TgSs").build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.Regex("ЦЕНЫ"), show_prices))
    app.add_handler(MessageHandler(filters.Regex("КУПИТЬ АЛМАЗЫ"), buy_diamonds))

    app.run_polling()