import os
import qrcode
from io import BytesIO
from PIL import Image
from dotenv import load_dotenv
from fastapi import FastAPI, Request, Response
from fastapi.responses import HTMLResponse, FileResponse
import uvicorn
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, InputFile, WebAppInfo
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes, ConversationHandler

load_dotenv()

# ==========================================
# YAHAN APNA BOT USERNAME DALO (bina @ ke)
# ==========================================
BOT_USERNAME = "Numberhackbuy_bot" 

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID", "7142188619"))
UPI_ID = os.getenv("UPI_ID", "BHARATPE2G0W0I1W6R16196@unitype")
UPI_NAME = os.getenv("UPI_NAME", "X Trader AI")
WEBHOOK_URL = os.getenv("WEBHOOK_URL")
UNLOCK_KEY = "6acd32"

WAITING_SCREENSHOT = 1
PENDING = {}
APPROVED = {}

api = FastAPI()
telegram_app = None

# ---------- QR Generator ----------
def generate_qr(amount: int, note: str) -> BytesIO:
    upi_link = f"upi://pay?pa={UPI_ID}&pn={UPI_NAME}&am={amount}&cu=INR&tn={note}"
    qr = qrcode.QRCode(version=1, box_size=10, border=3)
    qr.add_data(upi_link)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white").convert("RGB")
    buf = BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return buf

# ---------- /start ----------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    user_id = update.effective_user.id

    if user_id in APPROVED:
        kb = InlineKeyboardMarkup([[InlineKeyboardButton("🔓 Open Premium Hack", web_app=WebAppInfo(url=f"{WEBHOOK_URL}/premium?uid={user_id}&key={APPROVED[user_id]}"))]])
        await update.message.reply_text(f"✅ *You are already PREMIUM!*\n\n🔑 Key: `{APPROVED[user_id]}`\n\nOpen the app below 👇", parse_mode="Markdown", reply_markup=kb)
        return

    text = ("🤖 *X TRADER AI* 🤖\n━━━━━━━━━━━━━━━━━━━━\n\n🎮 *Demo Mode Active*\n\nNiche button se *Number Hack Demo* kholo.\nDemo me sab features try kar sakte ho.\n\n🔒 Real predictions ke liye *UNLOCK* karna padega.\n━━━━━━━━━━━━━━━━━━━━")
    kb = InlineKeyboardMarkup([
        [InlineKeyboardButton("🚀 Open Number Hack (DEMO)", web_app=WebAppInfo(url=f"{WEBHOOK_URL}/miniapp"))],
        [InlineKeyboardButton("🔓 Unlock Premium", callback_data="show_packages")],
    ])
    await update.message.reply_text(text, parse_mode="Markdown", reply_markup=kb)

# ---------- Routes ----------
@api.get("/miniapp", response_class=HTMLResponse)
async def serve_miniapp():
    # Ye miniapp.html file ko serve karega jo aapke GitHub folder me hai
    with open("miniapp.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

@api.get("/premium", response_class=HTMLResponse)
async def serve_premium(uid: int = 0, key: str = ""):
    if uid in APPROVED and APPROVED[uid] == key:
        # Ye hack_demo.html file ko serve karega (jo premium unlocked app hai)
        with open("hack_demo.html", "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read())
    # Agar key galat ho to wapas demo bhej do
    with open("miniapp.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

@api.post("/webhook/manual")
async def manual_payment(request: Request):
    data = await request.json()
    utr = data.get("utr")
    amount = data.get("amount")
    if telegram_app and utr:
        await telegram_app.bot.send_message(ADMIN_ID, f"💳 *MANUAL UTR RECEIVED*\n\n🧾 UTR: `{utr}`\n💰 Amount: ₹{amount}\n\nUser verification ke liye bot me aayega.", parse_mode="Markdown")
    return Response(status_code=200)

@api.post("/webhook")
async def telegram_webhook(request: Request):
    if telegram_app is None: return Response(status_code=503)
    data = await request.json()
    update = Update.de_json(data, telegram_app.bot)
    await telegram_app.update_queue.put(update)
    return Response(status_code=200)

# ---------- Show Packages ----------
async def show_packages(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.callback_query:
        q = update.callback_query
        await q.answer()
        send = q.message.reply_text
    else:
        send = update.message.reply_text

    text = ("🔥 *Premium Packages* 🔥\n━━━━━━━━━━━━━━━━━━━━\n\n📦 *Package 1:* 3 Days – ₹699\n📦 *Package 2:* 7 Days – ₹1299\n🚀 *Package 3:* Private Server – ₹1999\n\n━━━━━━━━━━━━━━━━━━━━\n👇 Select a package to continue")
    kb = InlineKeyboardMarkup([
        [InlineKeyboardButton("📦 3 Days – ₹699", callback_data="pkg_699")],
        [InlineKeyboardButton("📦 7 Days – ₹1299", callback_data="pkg_1299")],
        [InlineKeyboardButton("🚀 Private Server – ₹1999", callback_data="pkg_1999")],
    ])
    await send(text, parse_mode="Markdown", reply_markup=kb)

# ---------- Package Selected ----------
async def package_selected(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    amount = int(q.data.split("_")[1])
    context.user_data["amount"] = amount
    buf = generate_qr(amount, f"XTraderAI_{amount}")
    kb = InlineKeyboardMarkup([[InlineKeyboardButton("✅ I have paid – Upload Screenshot + UTR", callback_data="paid")]])
    await q.message.reply_photo(
        photo=InputFile(buf, filename=f"qr_{amount}.png"),
        caption=(f"💳 *Payment QR*\n\n💰 Amount: *₹{amount}*\n📱 UPI ID: `{UPI_ID}`\n👤 Name: {UPI_NAME}\n\n1️⃣ Scan QR / Pay on UPI ID\n2️⃣ Niche button se screenshot + UTR bhejo\n\n⚠️ Amount exact hona chahiye!"),
        parse_mode="Markdown", reply_markup=kb
    )

# ---------- Ask Screenshot ----------
async def ask_screenshot(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    await q.message.reply_text("📤 *Please send payment screenshot + UTR now.*\n\nScreenshot clearly dikhna chahiye (amount + UTR + date).\nScreenshot bhejne ke baad 12-digit UTR text me bhejo.")
    return WAITING_SCREENSHOT

# ---------- Receive Screenshot ----------
async def receive_screenshot(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    msg = update.message
    if not msg.photo:
        await msg.reply_text("❌ Please send a *screenshot image* only.", parse_mode="Markdown")
        return WAITING_SCREENSHOT

    amount = context.user_data.get("amount", "N/A")
    photo = msg.photo[-1]
    context.user_data.update({"photo_id": photo.file_id, "user_id": user.id, "full_name": user.full_name, "username": user.username})

    await msg.reply_text("✅ *Screenshot received!*\n\nAb apna *12-digit UTR number* text me bhejo.\n⏳ UTR bhejte hi admin ko verification ke liye jayega.", parse_mode="Markdown")
    return WAITING_SCREENSHOT

# ---------- Receive UTR ----------
async def receive_utr(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message
    utr = msg.text.strip()
    if not utr.isdigit() or len(utr) != 12:
        await msg.reply_text("❌ *Invalid UTR.* 12 digit ka number bhejo.", parse_mode="Markdown")
        return WAITING_SCREENSHOT

    uid = context.user_data.get("user_id")
    PENDING[uid] = {"amount": context.user_data.get("amount"), "utr": utr}

    await msg.reply_text("✅ *UTR received!*\n\nAdmin will verify and approve your payment.\n⏳ Please wait...", parse_mode="Markdown")

    admin_caption = (f"🔔 *NEW PAYMENT PROOF* 🔔\n━━━━━━━━━━━━━━━━━━━━\n"
                     f"👤 Name: *{context.user_data.get('full_name')}*\n"
                     f"🆔 User ID: `{uid}`\n"
                     f"📛 Username: @{context.user_data.get('username') if context.user_data.get('username') else 'N/A'}\n"
                     f"💰 Amount: *₹{context.user_data.get('amount')}*\n"
                     f"🧾 UTR: `{utr}`\n"
                     f"━━━━━━━━━━━━━━━━━━━━\nApprove or Reject:")
    kb = InlineKeyboardMarkup([[InlineKeyboardButton("✅ APPROVE", callback_data=f"approve_{uid}"), InlineKeyboardButton("❌ REJECT", callback_data=f"reject_{uid}")]])
    
    try:
        await context.bot.send_photo(chat_id=ADMIN_ID, photo=context.user_data.get("photo_id"), caption=admin_caption, parse_mode="Markdown", reply_markup=kb)
    except Exception as e:
        await msg.reply_text(f"⚠️ Admin send error: {e}")

    context.user_data.clear()
    return ConversationHandler.END

# ---------- Admin Approve/Reject ----------
async def admin_action(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    if update.effective_user.id != ADMIN_ID:
        await q.answer("Only admin can do this", show_alert=True)
        return

    action, uid_str = q.data.split("_", 1)
    uid = int(uid_str)

    if action == "approve":
        APPROVED[uid] = UNLOCK_KEY
        await q.edit_message_caption(f"✅ APPROVED — Key: `{UNLOCK_KEY}` sent to user.", parse_mode="Markdown")
        kb = InlineKeyboardMarkup([[InlineKeyboardButton("🔓 Open Premium Hack", web_app=WebAppInfo(url=f"{WEBHOOK_URL}/premium?uid={uid}&key={UNLOCK_KEY}"))]])
        try:
            await context.bot.send_message(chat_id=uid, text=f"🎉 *PAYMENT APPROVED!* 🎉\n\n🔑 Your Unlock Key: `{UNLOCK_KEY}`\n\nAb niche button se *Premium Number Hack* kholo:", parse_mode="Markdown", reply_markup=kb)
        except Exception:
            pass
        PENDING.pop(uid, None)

    elif action == "reject":
        await q.edit_message_caption("❌ REJECTED — user notified.")
        try:
            await context.bot.send_message(chat_id=uid, text="❌ *Payment Rejected.*\n\nScreenshot/UTR verify nahi hua.\nSupport: @DESIBILLAL1", parse_mode="Markdown")
        except Exception:
            pass
        PENDING.pop(uid, None)

# ---------- Cancel ----------
async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text("❌ Cancelled. /start dobara dabaye.")
    return ConversationHandler.END

# ---------- Setup Handlers ----------
def setup_handlers(app: Application):
    conv = ConversationHandler(
        entry_points=[CallbackQueryHandler(ask_screenshot, pattern="^paid$")],
        states={WAITING_SCREENSHOT: [MessageHandler(filters.PHOTO, receive_screenshot), MessageHandler(filters.TEXT & ~filters.COMMAND, receive_utr)]},
        fallbacks=[CommandHandler("cancel", cancel)]
    )
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(show_packages, pattern="^show_packages$"))
    app.add_handler(CallbackQueryHandler(package_selected, pattern="^pkg_"))
    app.add_handler(CallbackQueryHandler(admin_action, pattern="^(approve|reject)_"))
    app.add_handler(conv)

# ---------- Startup/Shutdown ----------
@api.on_event("startup")
async def on_startup():
    global telegram_app
    if not BOT_TOKEN or not WEBHOOK_URL:
        print("❌ BOT_TOKEN ya WEBHOOK_URL missing")
        return
    telegram_app = Application.builder().token(BOT_TOKEN).build()
    setup_handlers(telegram_app)
    await telegram_app.initialize()
    await telegram_app.start()
    await telegram_app.bot.set_webhook(url=f"{WEBHOOK_URL}/webhook")
    print(f"✅ Bot started. Webhook: {WEBHOOK_URL}/webhook")

@api.on_event("shutdown")
async def on_shutdown():
    global telegram_app
    if telegram_app:
        await telegram_app.stop()
        await telegram_app.shutdown()

if __name__ == "__main__":
    PORT = int(os.environ.get("PORT", 8443))
    uvicorn.run(api, host="0.0.0.0", port=PORT)
