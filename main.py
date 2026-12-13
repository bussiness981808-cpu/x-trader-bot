<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">
<title>Number Hack — Demo</title>
<script src="https://telegram.org/js/telegram-web-app.js"></script>
<link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@400;600;700;800&family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{--bg:#060816;--card:#0f1729;--card2:#111c33;--primary:#7c4dff;--secondary:#00e5ff;--pink:#ff4dbe;--soft:#9aa4c7;--green:#00e676;}
*{margin:0;padding:0;box-sizing:border-box;-webkit-tap-highlight-color:transparent;}
html,body{height:100%;}
body{background:radial-gradient(circle at top left,#1b1040 0%,transparent 35%),radial-gradient(circle at bottom right,#001f3f 0%,transparent 35%),var(--bg);min-height:100vh;display:flex;justify-content:center;align-items:flex-start;font-family:Inter,sans-serif;color:white;padding:15px;padding-top:30px;overflow-x:hidden;}
.phone{width:360px;max-width:100%;border-radius:28px;padding:18px;background:rgba(16,22,40,.95);border:1px solid rgba(255,255,255,.08);box-shadow:0 0 40px rgba(124,77,255,.35);backdrop-filter:blur(18px);}
.header{display:flex;justify-content:center;margin-bottom:18px;}
.server-status{display:flex;align-items:center;gap:9px;padding:13px 22px;border-radius:13px;background:rgba(0,230,118,.10);border:1px solid rgba(0,230,118,.4);color:#00e676;font-family:Orbitron,sans-serif;font-size:18px;font-weight:800;letter-spacing:1px;box-shadow:0 0 20px rgba(0,230,118,.2);white-space:nowrap;}
.online-dot{width:9px;height:9px;flex-shrink:0;border-radius:50%;background:#00e676;box-shadow:0 0 12px #00e676;animation:onlinePulse 1.2s infinite;}
@keyframes onlinePulse{0%,100%{opacity:1;box-shadow:0 0 10px #00e676}50%{opacity:.35;box-shadow:0 0 2px #00e676}}
.panel{background:linear-gradient(180deg,var(--card),var(--card2));border-radius:24px;padding:20px;border:1px solid rgba(255,255,255,.05);}
.toprow{display:flex;justify-content:space-between;align-items:center;gap:8px;}
.period{font-family:Orbitron,sans-serif;font-size:12px;color:var(--secondary);}
.period span{display:block;color:white;font-size:15px;margin-top:6px;word-break:break-all;}
.timer{font-family:Orbitron,sans-serif;font-size:22px;color:var(--pink);text-shadow:0 0 15px rgba(255,77,190,.8);white-space:nowrap;}
.circle-wrap{margin:28px 0;display:flex;flex-direction:column;align-items:center;}
.ring{width:220px;height:220px;border-radius:50%;position:relative;background:linear-gradient(var(--card),var(--card)) padding-box,linear-gradient(135deg,var(--primary),var(--secondary),var(--pink)) border-box;border:4px solid transparent;display:flex;justify-content:center;align-items:center;box-shadow:0 0 25px rgba(124,77,255,.5);transition:.25s;animation:rotateGlow 5s linear infinite;}
@keyframes rotateGlow{0%{filter:hue-rotate(0deg)}100%{filter:hue-rotate(360deg)}}
.ring::before{content:"";position:absolute;inset:14px;border-radius:50%;background:#09101f;box-shadow:inset 0 0 25px rgba(0,0,0,.7);}
.digit{position:relative;z-index:2;font-size:48px;font-family:Orbitron,sans-serif;font-weight:800;letter-spacing:2px;background:linear-gradient(180deg,var(--secondary),white);-webkit-background-clip:text;-webkit-text-fill-color:transparent;}
.label-pill{margin-top:18px;padding:10px 18px;border-radius:999px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.08);color:var(--soft);font-size:12px;font-weight:600;letter-spacing:1px;text-align:center;}
.actions{display:flex;flex-direction:column;gap:14px;}
.predict{padding:14px;border:none;border-radius:16px;font-weight:800;font-size:15px;cursor:pointer;color:white;background:linear-gradient(135deg,var(--primary),var(--pink));box-shadow:0 0 20px rgba(124,77,255,.5);transition:.25s;font-family:Inter,sans-serif;}
.predict:active{transform:scale(.97);}
.unlock{padding:15px;border:none;border-radius:16px;font-weight:900;font-size:16px;cursor:pointer;color:#fff;background:linear-gradient(135deg,#ff4dbe,#7c4dff);box-shadow:0 0 25px rgba(255,77,190,.6);margin-top:8px;font-family:Inter,sans-serif;letter-spacing:1px;animation:pulseUnlock 1.5s infinite;}
@keyframes pulseUnlock{0%,100%{box-shadow:0 0 20px rgba(255,77,190,.5)}50%{box-shadow:0 0 35px rgba(255,77,190,.9)}}
.small-row{display:flex;gap:12px;}
.auto,.clear{flex:1;padding:12px;border-radius:14px;border:1px solid rgba(255,255,255,.08);background:rgba(255,255,255,.04);color:white;font-weight:700;cursor:pointer;font-family:Inter,sans-serif;}
.auto.on{background:linear-gradient(135deg,#7c4dff,#00e5ff);}
.history{margin-top:18px;padding:16px;background:linear-gradient(180deg,#111c33,#0b1223);border:1px solid rgba(0,229,255,.18);border-radius:20px;}
.history-title{font-family:Orbitron,sans-serif;font-size:14px;font-weight:800;text-align:center;color:#00e5ff;margin-bottom:16px;letter-spacing:1px;}
.history-head,.history-row{display:grid;grid-template-columns:1fr 75px;align-items:center;gap:8px;padding:12px 8px;}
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
  <div class="header"><div class="server-status"><span class="online-dot"></span> NUMBER SERVER</div></div>
  <div class="panel">
    <div class="toprow">
      <div class="period">PERIOD: <span id="period">WAITING...</span></div>
      <div class="timer" id="timer">00:60</div>
    </div>
    <div class="circle-wrap">
      <div class="ring"><div class="digit" id="digit">?</div></div>
      <div class="label-pill" id="label">DEMO MODE</div>
    </div>
    <div class="actions">
      <button class="predict" id="predictBtn">PREDICT NUMBER</button>
      <div class="small-row">
        <button class="auto" id="autoBtn">AUTO MODE</button>
        <button class="clear" id="clearBtn">CLEAR</button>
      </div>
      <button class="unlock" id="unlockBtn">🔓 UNLOCK NUMBER HACK</button>
    </div>
  </div>
  <div class="history">
    <div class="history-title">LAST 10 RESULT</div>
    <div class="history-head"><span>PERIOD NUMBER</span><span style="text-align:center">RESULT</span></div>
    <div id="historyList"><div class="loading">Loading results...</div></div>
    <div class="history-status" id="historyStatus">CONNECTING TO SERVER...</div>
  </div>
  <div class="footer">TELEGRAM : @DESIBILLAL1</div>
</div>

<script>
// Turant load karne ke liye Telegram WebApp ready
try{ if(window.Telegram&&Telegram.WebApp){Telegram.WebApp.ready();Telegram.WebApp.expand();} }catch(e){}

const digitEl=document.getElementById("digit"),timerEl=document.getElementById("timer"),periodEl=document.getElementById("period"),labelEl=document.getElementById("label"),predictBtn=document.getElementById("predictBtn"),autoBtn=document.getElementById("autoBtn"),clearBtn=document.getElementById("clearBtn"),unlockBtn=document.getElementById("unlockBtn"),historyList=document.getElementById("historyList"),historyStatus=document.getElementById("historyStatus");

let autoMode=false,lastAutoMinute=-1;

function makePrediction(){
  digitEl.innerText="🔒";
  labelEl.innerText="LOCKED — PURCHASE TO UNLOCK";
  labelEl.style.color="#ff4dbe";
}

predictBtn.addEventListener("click",makePrediction);

autoBtn.addEventListener("click",()=>{
  autoMode=!autoMode;
  if(autoMode){autoBtn.innerText="AUTO ON";autoBtn.classList.add("on");makePrediction();}
  else{autoBtn.innerText="AUTO MODE";autoBtn.classList.remove("on");}
});

clearBtn.addEventListener("click",()=>{digitEl.innerText="?";labelEl.innerText="DEMO MODE";labelEl.style.color="#9aa4c7";});

// UNLOCK → open bot
unlockBtn.addEventListener("click",()=>{
  const botUser = "Numberhackbuy_bot"; 
  const url = "https://t.me/" + botUser + "?start=unlock";
  if(window.Telegram && Telegram.WebApp && Telegram.WebApp.openTelegramLink){
    Telegram.WebApp.openTelegramLink(url);
  } else {
    window.open(url,"_blank");
  }
});

function updateTimer(){
  const now=new Date(),seconds=now.getSeconds(),remaining=60-seconds;
  timerEl.innerText=`00:${String(remaining).padStart(2,"0")}`;
  const Y=now.getUTCFullYear(),M=String(now.getUTCMonth()+1).padStart(2,"0"),D=String(now.getUTCDate()).padStart(2,"0");
  const totalMinutes=now.getUTCHours()*60+now.getUTCMinutes();
  periodEl.innerText=`${Y}${M}${D}1000${10001+totalMinutes}`;
  if(autoMode&&seconds===0&&lastAutoMinute!==totalMinutes){lastAutoMinute=totalMinutes;makePrediction();}
}
setInterval(updateTimer,1000);updateTimer();

// FIX: Fetch API ko setTimeout se call kiya taaki page load block na ho
const API_URL="https://draw.ar-lottery01.com/WinGo/WinGo_1M/GetHistoryIssuePage.json";
let isFetching=false;

async function fetchHistory(){
  if(isFetching)return; isFetching=true;
  try{
    const r=await fetch(`${API_URL}?ts=${Date.now()}`,{cache:"no-store"});
    const d=await r.json();
    const results=d?.data?.list||d?.data?.records||d?.list||[];
    if(!Array.isArray(results)||!results.length)throw new Error("No data");
    historyList.innerHTML=results.slice(0,10).map(item=>{
      const period=item.issueNumber??item.issue??item.period??"--";
      const result=item.number??item.result??item.openNumber??"--";
      return `<div class="history-row"><span>${escapeHTML(period)}</span><span>${escapeHTML(result)}</span></div>`;
    }).join("");
    historyStatus.innerText="● LIVE DATA CONNECTED";
    historyStatus.style.color="#00e676";
  }catch(e){
    historyStatus.innerText="API CONNECTION ERROR";
    historyStatus.style.color="#ff4dbe";
  }finally{
    isFetching=false;
    // FIX: setInterval ki jagah setTimeout use kiya, taaki load block na ho
    setTimeout(fetchHistory, 5000); 
  }
}

function escapeHTML(v){return String(v).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#039;"})[c]);}

// FIX: Page load hone ke 1 second baad API call karo
setTimeout(fetchHistory, 1000);
</script>
</body>
</html>
