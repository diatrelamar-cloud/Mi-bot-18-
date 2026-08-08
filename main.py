import asyncio
from telegram import Bot, InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# 1. PEGA AQUÍ EL TOKEN QUE TE DIO BOTFATHER
TOKEN = "8350116486:AAGWEKPSwnXuBNH9aR4GLK4n3n1BN-p9MZM"

# 2. PEGA AQUÍ EL ENLACE O ID DE TU CANAL PRIVADO (EJ: https://t.me...)
ENLACE_CANAL = "https://t.me/+Dx2cEIwmbY1jY2Yx"

# Comando /start: Cuando el usuario entra al chat del bot
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Creamos botones interactivos en inglés y español para verificar edad
    keyboard = [
        [
            InlineKeyboardButton("Yes, I am 18+ 🔞", callback_data='adulto'),
            InlineKeyboardButton("No, Exit ❌", callback_data='menor')
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "WARNING: This bot contains adult content (+18). You must be of legal age to enter.\n\n"
        "ADVERTENCIA: Este bot contiene contenido para adultos (+18). Debes ser mayor de edad para ingresar.",
        reply_markup=reply_markup
    )

# Manejo de las respuestas de los botones
async def responder_boton(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == 'adulto':
        # Si confirma ser mayor, le entregamos el enlace al canal privado
        await query.edit_message_text(
            text=f"Access Granted / Acceso Concedido. 🔥\nClick here to join / Entra aquí: {ENLACE_CANAL}"
        )
    elif query.data == 'menor':
        await query.edit_message_text(text="Access Denied / Acceso Denegado. You must leave this bot.")

def main():
    # Iniciamos la aplicación del bot
    app = Application.builder().token(TOKEN).build()

    # Comandos y acciones
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(responder_boton))

    # El bot se queda escuchando permanentemente
    print("Bot +18 encendido y funcionando...")
    app.run_polling()

if __name__ == '__main__':
    main()
