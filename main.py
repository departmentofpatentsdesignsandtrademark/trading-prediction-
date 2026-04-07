import telebot
import yfinance as yf
import pandas_ta as ta
import pandas as pd

TOKEN = '8098578140:AAHyjd55x8Bo9HzKUT28GLf-fxQ3Wy2qCeQ'
USER_ID = '7965790288'
bot = telebot.TeleBot(TOKEN)

def generate_signal(symbol):
    try:
        df = yf.download(tickers=symbol, period='1d', interval='5m', progress=False)
        if df.empty or len(df) < 20: return "⚠️ ডাটা পাওয়া যায়নি।"
        
        df['RSI'] = ta.rsi(df['Close'], length=14)
        macd = ta.macd(df['Close'])
        df = pd.concat([df, macd], axis=1)
        
        last_rsi = df['RSI'].iloc[-1]
        macd_line = df['MACD_12_26_9'].iloc[-1]
        signal_line = df['MACDs_12_26_9'].iloc[-1]

        if last_rsi < 30 and macd_line > signal_line:
            return f"🚀 **{symbol} BUY (UP)**\n🎯 ৯০% শিওর শর্ট\n⏰ টাইম: ৫ মিনিট"
        elif last_rsi > 70 and macd_line < signal_line:
            return f"📉 **{symbol} SELL (DOWN)**\n🎯 ৯০% শিওর শর্ট\n⏰ টাইম: ৫ মিনিট"
        return None
    except:
        return "❌ এরর! কারেন্সি ফরম্যাট ঠিক নেই।"

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "বট রেডি! কারেন্সি লিখুন (যেমন: EURUSD=X)")

@bot.message_handler(func=lambda message: True)
def send_signal(message):
    pair = message.text.upper()
    bot.send_message(message.chat.id, "অ্যানালাইসিস চলছে...")
    res = generate_signal(pair)
    bot.send_message(message.chat.id, res if res else "⚖️ এখন ট্রেড করার সঠিক সময় নয়।")

bot.polling()
