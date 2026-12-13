import os
import qrcode
from io import BytesIO
from PIL import Image
from dotenv import load_dotenv
from fastapi import FastAPI, Request, Response
from fastapi.responses import HTMLResponse
import uvicorn
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, InputFile, WebAppInfo
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes, ConversationHandler

load_dotenv()

# ==========================================
# SETTINGS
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

# ==========================================
# LOGIN HTML (Jo aapne diya hai)
# ==========================================
LOGIN_HTML = """
<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>X TRADER AI LOGIN</title>
<link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;800&family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>
:root {--bg:#050816;--primary:#7c3aed;--secondary:#00e5ff;--pink:#ff3cac;--green:#6cff32;--soft:#9aa4b2;}
* {margin:0;padding:0;box-sizing:border-box;}
html {min-height:100%;overflow-y:auto;}
body {min-height:100vh;min-height:100dvh;display:flex;justify-content:center;align-items:center;overflow-x:hidden;overflow-y:auto;padding:10px;font-family:Inter,sans-serif;background:radial-gradient(circle at top left,#27104a 0%,transparent 35%),radial-gradient(circle at bottom right,#001f3f 0%,transparent 40%),var(--bg);color:white;}
.phone {width:min(390px,95vw);height:min(820px,95dvh);min-height:400px;background:rgba(12,16,28,.95);border-radius:34px;border:1px solid rgba(255,255,255,.08);backdrop-filter:blur(18px);box-shadow:0 0 50px rgba(124,58,237,.35),inset 0 0 40px rgba(255,255,255,.03);overflow:hidden;position:relative;flex-shrink:0;}
.punch {position:absolute;top:12px;left:50%;transform:translateX(-50%);width:130px;height:28px;border-radius:20px;background:#0a0f1f;z-index:5;}
.camera {position:absolute;top:20px;left:50%;transform:translateX(-50%);width:12px;height:12px;border-radius:50%;background:linear-gradient(135deg,#00e5ff,#7c3aed);box-shadow:0 0 10px #00e5ff;z-index:6;}
.screen {position:absolute;inset:55px 14px 14px;border-radius:26px;overflow-y:auto;overflow-x:hidden;-webkit-overflow-scrolling:touch;overscroll-behavior-y:contain;scrollbar-width:thin;scrollbar-color:#7c3aed #111827;background:linear-gradient(180deg,#111827,#0a0f1c);padding:26px 22px;}
.screen::-webkit-scrollbar {width:5px;}
.screen::-webkit-scrollbar-track {background:#111827;}
.screen::-webkit-scrollbar-thumb {background:linear-gradient(#7c3aed,#00e5ff);border-radius:10px;}
.logo-box {width:85px;height:85px;border-radius:24px;margin:auto;background:linear-gradient(135deg,var(--primary),var(--secondary),var(--pink));display:flex;justify-content:center;align-items:center;box-shadow:0 0 35px rgba(124,58,237,.5);animation:float 3s ease-in-out infinite;}
@keyframes float {0%,100% {transform:translateY(0px);}50% {transform:translateY(-8px);}}
.logo-box span {font-family:Orbitron;font-size:30px;font-weight:800;}
.title {margin-top:22px;text-align:center;font-family:Orbitron;font-size:24px;font-weight:800;background:linear-gradient(90deg,var(--secondary),var(--pink));-webkit-background-clip:text;-webkit-text-fill-color:transparent;}
.subtitle {text-align:center;margin-top:8px;color:var(--soft);font-size:13px;}
.card {margin-top:30px;padding:22px;border-radius:24px;background:linear-gradient(180deg,rgba(255,255,255,.03),rgba(255,255,255,.01));border:1px solid rgba(255,255,255,.05);}
label {display:block;margin-bottom:8px;font-size:13px;color:#c9d1e8;}
.input {height:56px;border-radius:16px;display:flex;align-items:center;padding:0 18px;background:#0c1325;border:1px solid rgba(255,255,255,.05);transition:.25s;}
.input:focus-within {border-color:var(--secondary);box-shadow:0 0 15px rgba(0,229,255,.25);}
.input input {width:100%;border:none;outline:none;background:transparent;color:white;font-size:15px;}
.input input::placeholder {color:#7682a2;}
.btn {width:100%;height:54px;border:none;border-radius:18px;cursor:pointer;font-weight:800;font-size:14px;margin-top:16px;transition:.25s;}
.btn:hover {transform:translateY(-2px) scale(1.02);}
.btn:disabled {opacity:.6;cursor:not-allowed;transform:none;}
.primary {color:white;background:linear-gradient(135deg,var(--primary),var(--pink));box-shadow:0 0 24px rgba(255,60,172,.35);}
.success-card {display:none;margin-top:24px;padding:22px;border-radius:22px;text-align:center;background:linear-gradient(135deg,rgba(108,255,50,.12),rgba(0,229,255,.08));border:1px solid rgba(108,255,50,.25);}
.success-card h2 {font-size:20px;margin-bottom:10px;color:var(--green);}
.success-card p {color:#c8ffd7;font-size:14px;line-height:1.6;}
.toast {position:absolute;left:50%;transform:translateX(-50%);bottom:22px;min-width:250px;max-width:90%;padding:14px 18px;border-radius:16px;background:#101827;border:1px solid rgba(255,255,255,.08);color:white;text-align:center;display:none;z-index:10;}
.toast.error {border-color:#ff3c7c;color:#ffd6e4;}
@media(max-height:550px) {body {align-items:flex-start;}.phone {height:95dvh;}}
</style>
</head>
<body>
<div class="phone">
  <div class="punch"></div>
  <div class="camera"></div>
  <div class="screen">
    <div class="logo-box"><span>X</span></div>
    <div class="title">X TRADER AI</div>
    <div class="subtitle">SECURE LOGIN SYSTEM</div>
    <div class="card">
      <label>ENTER LICENSE KEY</label>
      <div class="input">
        <input id="loginKey" type="text" placeholder="XXXX-XXXX-XXXX" autocomplete="off">
      </div>
      <button class="btn primary" id="loginBtn">LOGIN NOW</button>
      <div class="success-card" id="successCard">
        <h2>KEY NOT ACTIVATED</h2>
        <p id="successText">This key is not activated yet.<br><br>Click below to activate 👇</p>
        <button class="btn primary" id="activateBtn">ACTIVATE</button>
      </div>
    </div>
  </div>
  <div class="toast" id="toast"></div>
</div>

<script type="module">
// Koi Firebase nahi, direct bot ki key check karega
const toast = document.getElementById("toast");
const successCard = document.getElementById("successCard");
const loginBtn = document.getElementById("loginBtn");
const loginKey = document.getElementById("loginKey");
const CORRECT_KEY = "6acd32"; // Bot wali key

function showToast(msg,error=false) {
  toast.innerText = msg;
  toast.classList.toggle("error", error);
  toast.style.display = "block";
  setTimeout(()=>{toast.style.display = "none";}, 2500);
}

async function login() {
  const key = loginKey.value.trim();
  if(!key) { showToast("Please Enter Key", true); return; }
  
  loginBtn.innerText = "VERIFYING...";
  loginBtn.disabled = true;

  // Check if key is correct
  if (key === CORRECT_KEY) {
    showToast("Key Verified! Opening App...");
    setTimeout(()=>{
      window.location.href = window.location.href.split('?')[0] + "?verified=true";
    }, 1000);
  } else {
    showToast("Invalid License Key", true);
    loginBtn.disabled = false;
    loginBtn.innerText = "LOGIN NOW";
  }
}

loginBtn.addEventListener("click", login);
loginKey.addEventListener("keypress", e=>{ if(e.key === "Enter") { login(); }});
</script>
</body>
</html>
"""

# ==========================================
# PREMIUM HACK HTML (Prediction App)
# ==========================================
PREMIUM_HTML = """
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">
<title>Number Hack — Premium</title>
<script src="https://telegram.org/js/telegram-web-app.js"></script>
<link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@400;600;700;800&family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{--bg:#060816;--card:#0f1729;--card2:#111c33;--primary:#7c4dff;--secondary:#00e5ff;--pink:#ff4dbe;--soft:#9aa4c7;--green:#00e676;}
*{margin:0;padding:0;box-sizing:border-box;-webkit-tap-highlight-color:transparent;}
body{background:radial-gradient(circle at top left,#1b1040 0%,transparent 35%),radial-gradient(circle at bottom right,#001f3f 0%,transparent 35%),var(--bg);min-height:100vh;display:flex;justify-content:center;align-items:flex-start;font-family:Inter,sans-serif;color:white;padding:15px;padding-top:30px;}
.phone{width:360px;max-width:100%;border-radius:28px;padding:18px;background:rgba(16,22,40,.95);border:1px solid rgba(255,255,255,.08);box-shadow:0 0 40px rgba(0,230,118,.35);}
.header{display:flex;justify-content:center;margin-bottom:18px;}
.server-status{display:flex;align-items:center;gap:9px;padding:13px 22px;border-radius:13px;background:rgba(0,230,118,.10);border:1px solid rgba(0,230,118,.4);color:#00e676;font-family:Orbitron,sans-serif;font-size:18px;font-weight:800;letter-spacing:1px;box-shadow:0 0 20px rgba(0,230,118,.2);}
.online-dot{width:9px;height:9px;border-radius:50%;background:#00e676;box-shadow:0 0 12px #00e676;animation:onlinePulse 1.2s infinite;}
@keyframes onlinePulse{0%,100%{opacity:1}50%{opacity:.35}}
.panel{background:linear-gradient(180deg,var(--card),var(--card2));border-radius:24px;padding:20px;border:1px solid rgba(255,255,255,.05);}
.toprow{display:flex;justify-content:space-between;align-items:center;gap:8px;}
.period{font-family:Orbitron,sans-serif;font-size:12px;color:var(--secondary);}
.period span{display:block;color:white;font-size:15px;margin-top:6px;word-break:break-all;}
.timer{font-family:Orbitron,sans-serif;font-size:22px;color:var(--pink);white-space:nowrap;}
.circle-wrap{margin:28px 0;display:flex;flex-direction:column;align-items:center;}
.ring{width:220px;height:220px;border-radius:50%;position:relative;background:linear-gradient(var(--card),var(--card)) padding-box,linear-gradient(135deg,var(--primary),var(--secondary),var(--pink)) border-box;border:4px solid transparent;display:flex;justify-content:center;align-items:center;box-shadow:0 0 25px rgba(0,230,118,.5);animation:rotateGlow 5s linear infinite;}
@keyframes rotateGlow{0%{filter:hue-rotate(0deg)}100%{filter:hue-rotate(360deg)}}
.ring::before{content:"";position:absolute;inset:14px;border-radius:50%;background:#09101f;}
.digit{position:relative;z-index:2;font-size:48px;font-family:Orbitron,sans-serif;font-weight:800;background:linear-gradient(180deg,var(--green),white);-webkit-background-clip:text;-webkit-text-fill-color:transparent;}
.label-pill{margin-top:18px;padding:10px 18px;border-radius:999px;background:rgba(0,230,118,.1);border:1px solid rgba(0,230,118,.4);color:var(--green);font-size:12px;font-weight:700;text-align:center;}
.actions{display:flex;flex-direction:column;gap:14px;}
.predict{padding:14px;border:none;border-radius:16px;font-weight:800;font-size:15px;cursor:pointer;color:white;background:linear-gradient(135deg,#00e676,#00b0ff);box-shadow:0 0 20px rgba(0,230,118,.5);font-family:Inter,sans-serif;}
.small-row{display:flex;gap:12px;}
.auto,.clear{flex:1;padding:12px;border-radius:14px;border:1px solid rgba(255,255,255,.08);background:rgba(255,255,255,.04);color:white;font-weight:700;cursor:pointer;}
.auto.on{background:linear-gradient(135deg,#00e676,#00b0ff);}
.history{margin-top:18px;padding:16px;background:linear-gradient(180deg,#111c33,#0b1223);border:1px solid rgba(0,229,255,.18);border-radius:20px;}
.history-title{font-family:Orbitron,sans-serif;font-size:14px;font-weight:800;text-align:center;color:#00e5ff;margin-bottom:16px;}
.history-head,.history-row{display:grid;grid-template-columns:1fr 75px;gap:8px;padding:12px 8px;}
.history-head{color:#9aa4c7;font-size:10px;font-weight:800;border-bottom:1px solid #26334d;}
.history-row{color:white;font-size:11px;font-weight:600;border-bottom:1px solid rgba(255,255,255,.06);}
.history-row:last-child{border-bottom:none;}
.history-row span:last-child{color:#00e5ff;font-family:Orbitron,sans-serif;font-size:16px;text-align:center;}
.loading{padding:20px 5px;text-align:center;color:#9aa4c7;font-size:12px;}
.history-status{text-align:center;font-size:10px;color:#9aa4c7;margin-top:12px;}
.footer{text-align:center;margin-top:16px;color:var(--soft);font-size:10px;}
</style>
</head>
<body>
<div class="phone">
  <div class="header"><div class="server-status"><span class="online-dot"></span> PREMIUM ACTIVE</div></div>
  <div class="panel">
    <div class="toprow">
      <div class="period">PERIOD: <span id="period">WAITING...</span></div>
      <div class="timer" id="timer">00:60</div>
    </div>
    <div class="circle-wrap">
      <div class="ring"><div class="digit" id="digit">?</div></div>
      <div class="label-pill" id="label">✅ UNLOCKED — PREMIUM</div>
    </div>
    <div class="actions">
      <button class="predict" id="predictBtn">PREDICT NUMBER</button>
      <div class="small-row">
        <button class="auto" id="autoBtn">AUTO MODE</button>
        <button class="clear" id="clearBtn">CLEAR</button>
      </div>
    </div>
  </div>
  <div class="history">
    <div class="history-title">LAST 10 RESULT</div>
    <div class="history-head"><span>PERIOD NUMBER</span><span style="text-align:center">RESULT</span></div>
    <div id="historyList"><div class="loading">Loading results...</div></div>
    <div class="history-status" id="historyStatus">CONNECTING...</div>
  </div>
  <div class="footer">TELEGRAM : @DESIBILLAL1</div>
</div>

<script>
try{ if(window.Telegram&&Telegram.WebApp){Telegram.WebApp.ready();Telegram.WebApp.expand();} }catch(e){}
const digitEl=document.getElementById("digit"),timerEl=document.getElementById("timer"),periodEl=document.getElementById("period"),labelEl=document.getElementById("label"),predictBtn=document.getElementById("predictBtn"),autoBtn=document.getElementById("autoBtn"),clearBtn=document.getElementById("clearBtn"),historyList=document.getElementById("historyList"),historyStatus=document.getElementById("historyStatus");
let autoMode=false,lastAutoMinute=-1;

function makePrediction(){
  const num=Math.floor(Math.random()*10);
  digitEl.innerText=num;
  labelEl.innerText="✅ PREDICTION READY";
  labelEl.style.color="#00e676";
}
predictBtn.addEventListener("click",makePrediction);
autoBtn.addEventListener("click",()=>{autoMode=!autoMode;if(autoMode){autoBtn.innerText="AUTO ON";autoBtn.classList.add("on");makePrediction();}else{autoBtn.innerText="AUTO MODE";autoBtn.classList.remove("on");}});
clearBtn.addEventListener("click",()=>{digitEl.innerText="?";labelEl.innerText="✅ UNLOCKED — PREMIUM";});

function updateTimer(){
  const now=new Date(),seconds=now.getSeconds(),remaining=60-seconds;
  timerEl.innerText=`00:${String(remaining).padStart(2,"0")}`;
  const Y=now.getUTCFullYear(),M=String(now.getUTCMonth()+1).padStart(2,"0"),D=String(now.getUTCDate()).padStart(2,"0");
  const totalMinutes=now.getUTCHours()*60+now.getUTCMinutes();
  periodEl.innerText=`${Y}${M}${D}1000${10001+totalMinutes}`;
  if(autoMode&&seconds===0&&lastAutoMinute!==totalMinutes){lastAutoMinute=totalMinutes;makePrediction();}
}
setInterval(updateTimer,1000);updateTimer();

const API_URL="https://draw.ar-lottery01.com/WinGo/WinGo_1M/GetHistoryIssuePage.json";let isFetching=false;
async function fetchHistory(){if(isFetching)return; isFetching=true;try{const r=await fetch(`${API_URL}?ts=${Date.now()}`,{cache:"no-store"});const d=await r.json();const results=d?.data?.list||d?.data?.records||d?.list||[];if(!Array.isArray(results)||!results.length)throw new Error("No data");historyList.innerHTML=results.slice(0,10).map(item=>{const period=item.issueNumber??item.issue??item.period??"--";const result=item.number??item.result??item.openNumber??"--";return `<div class="history-row"><span>${escapeHTML(period)}</span><span>${escapeHTML(result)}</span></div>`;}).join("");historyStatus.innerText="● LIVE DATA CONNECTED";historyStatus.style.color="#00e676";}catch(e){historyStatus.innerText="API ERROR";historyStatus.style.color="#ff4dbe";}finally{isFetching=false;}}
function escapeHTML(v){return String(v).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#039;"})[c]);}
fetchHistory();setInterval(fetchHistory,5000);
</script>
</body>
</html>
"""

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
    with open("miniapp.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

@api.get("/premium", response_class=HTMLResponse)
async def serve_premium(uid: int = 0, key: str = "", verified: str = "false"):
    if uid in APPROVED and APPROVED[uid] == key:
        # Login Page check
        if verified == "true":
            return HTMLResponse(content=PREMIUM_HTML)
        else:
            return HTMLResponse(content=LOGIN_HTML)
    return HTMLResponse(content="Invalid Key")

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
