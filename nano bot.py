from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from ping3 import ping

TOKEN = "8777458665:AAEHKMnRaDM_sUHgxBs3S_U5w2lY6qMWtuE"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Send host to check Alive ✅ or Dead ❌")

def check_host(host):
    try:
        response = ping(host, timeout=2)
        if response:
            return "Alive ✅"
        else:
            return "Dead ❌"
    except:
        return "Error ⚠️"

async def scan(update: Update, context: ContextTypes.DEFAULT_TYPE):
    hosts = update.message.text.split()
    results = []

    for host in hosts:
        results.append(f"{host} → {check_host(host)}")

    await update.message.reply_text("\n".join(results))

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, scan))

print("Bot running...")
app.run_polling()