import ccxt
import requests
import time

# بيانات الربط
API_TOKEN = '8072428631:AAF9zchwuXsW8glnquFD7pXiG4BGCRvnO7M'
CHAT_ID = '7632419689'
SYMBOL = 'BTC/USDT'

exchange = ccxt.binance()

def send_msg(text):
    try:
        url = f"https://api.telegram.org/bot{API_TOKEN}/sendMessage"
        requests.post(url, data={'chat_id': CHAT_ID, 'text': text, 'parse_mode': 'Markdown'})
    except:
        pass

def run():
    print("📡 رادار Sovereign بدأ العمل...")
    send_msg("🚀 **رادار Sovereign انطلق من GitHub إلى Render!**\nجاري مراقبة الحيتان الآن...")
    
    while True:
        try:
            order_book = exchange.fetch_order_book(SYMBOL, limit=20)
            big_buys = [b for b in order_book['bids'] if b[1] > 15]
            big_sells = [a for a in order_book['asks'] if a[1] > 15]

            if len(big_buys) > len(big_sells):
                price = order_book['bids'][0][0]
                send_msg(f"🟢 **تنبيه شراء حيتان**\n💰 السعر الحالي: `{price}`\n🎯 الحالة: ضغط شراء قوي.")
            elif len(big_sells) > len(big_buys):
                price = order_book['asks'][0][0]
                send_msg(f"🔴 **تنبيه بيع حيتان**\n💰 السعر الحالي: `{price}`\n🎯 الحالة: ضغط بيع قوي.")
            
            time.sleep(60)
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(10)

if __name__ == "__main__":
    run()
