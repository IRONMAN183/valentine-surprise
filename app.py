from flask import Flask, render_template_string

app = Flask(__name__, static_folder="static")

HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Be My Valentine</title>
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<style>
body {
    margin: 0;
    height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    background: linear-gradient(135deg, #1f1f1f, #3a3a3a);
    font-family: Arial, sans-serif;
    color: white;
    text-align: center;
    overflow: hidden;
}

.card {
    background: rgba(255,255,255,0.12);
    padding: 40px;
    border-radius: 25px;
    box-shadow: 0 25px 50px rgba(0,0,0,0.6);
    max-width: 420px;
}

button {
    border: none;
    padding: 12px 26px;
    font-size: 16px;
    border-radius: 30px;
    cursor: pointer;
    margin: 12px;
}

#yes { background: #22c55e; color: white; }
#no { background: #ef4444; color: white; position: relative; }

.valentine-bg {
    background: linear-gradient(135deg, #ff5f8f, #ff9a9e);
}

/* Heart photo layout */
.heart {
    position: relative;
    width: 220px;
    height: 200px;
    margin: 25px auto;
}

.heart img {
    position: absolute;
    width: 140px;
    height: 140px;
    border-radius: 20px;
    object-fit: cover;
    box-shadow: 0 15px 30px rgba(0,0,0,0.35);
}

.heart img:first-child { left: 0; top: 20px; }
.heart img:last-child { right: 0; top: 20px; }

/* Shake animation */
.shake {
    animation: shake 1.2s infinite;
}

@keyframes shake {
    0% { transform: translate(0); }
    20% { transform: translate(-2px, 2px); }
    40% { transform: translate(2px, -2px); }
    60% { transform: translate(-2px, -2px); }
    80% { transform: translate(2px, 2px); }
    100% { transform: translate(0); }
}

/* Confetti */
.confetti {
    position: fixed;
    width: 8px;
    height: 14px;
    top: -10px;
    animation: fall 3s linear forwards;
}

@keyframes fall {
    to {
        transform: translateY(100vh) rotate(720deg);
        opacity: 0;
    }
}

#musicBtn {
    position: fixed;
    top: 20px;
    right: 20px;
    background: rgba(255,255,255,0.25);
    color: white;
    border: none;
    padding: 10px 18px;
    border-radius: 20px;
    cursor: pointer;
}

/* Countdown */
#countdown {
    font-size: 22px;
    margin-top: 20px;
    font-weight: bold;
}
</style>
</head>

<body>

<audio id="bgMusic" loop>
    <source src="/static/music.mp3" type="audio/mpeg">
</audio>

<!-- PAGE 1 -->
<div class="card" id="homePage">
    <p>
        Please do not show this to anyone.<br><br>
        If you show this, I will contact my lawyer and this will be the last time.<br><br>
        <strong>PLEASE PRESS "YES" IF YOU AGREE WITH IT.</strong>
    </p>

    <button id="yes" onclick="agreeAndCelebrate()">YES</button>
    <button id="no" onmouseover="moveNo(this)">NO</button>
</div>

<!-- PAGE 2 -->
<div class="card" id="valentinePage" style="display:none;">
    <button id="musicBtn" onclick="playMusic()">▶ Play Music ❤️</button>

    <h1 class="shake">I AM VERY HORNEY ON MONDAY FULL ON FIRE 😂</h1>

    <div class="heart">
        <img src="/static/photo1.jpg">
        <img src="/static/photo2.jpg">
    </div>

    <h1 class="shake">Yo papa P susila will you be my Valentine ? 💌</h1>

    <button id="yes" onclick="finalCelebrate()">Yes 💕</button>
    <button id="no" onmouseover="moveNo(this)">No 😅</button>
</div>

<script>
function moveNo(btn) {
    const x = Math.random() * 300 - 150;
    const y = Math.random() * 300 - 150;
    btn.style.transform = `translate(${x}px, ${y}px)`;
}

function playMusic() {
    document.getElementById("bgMusic").play();
    document.getElementById("musicBtn").style.display = "none";
}

function createConfetti(amount) {
    for (let i = 0; i < amount; i++) {
        const confetti = document.createElement("div");
        confetti.className = "confetti";
        confetti.style.left = Math.random() * 100 + "vw";
        confetti.style.backgroundColor =
            `hsl(${Math.random() * 360}, 100%, 50%)`;
        confetti.style.animationDuration =
            (Math.random() * 2 + 2) + "s";
        document.body.appendChild(confetti);

        setTimeout(() => confetti.remove(), 3000);
    }
}

/* YES on Page 1 */
function agreeAndCelebrate() {
    createConfetti(80);

    setTimeout(() => {
        document.getElementById("homePage").style.display = "none";
        document.getElementById("valentinePage").style.display = "block";
        document.body.classList.add("valentine-bg");
    }, 1200);
}

/* YES on Page 2 */
function finalCelebrate() {
    createConfetti(150);

    setTimeout(() => {
        showCountdown();
    }, 1200);
}

/* ⏳ Countdown to Feb 14 */
function showCountdown() {
    document.body.innerHTML = `
        <div style="
            height:100vh;
            display:flex;
            align-items:center;
            justify-content:center;
            background: linear-gradient(135deg, #ff5f8f, #ff9a9e);
            font-family: Arial;
            color:white;
            text-align:center;
        ">
            <div>
                <h1 style="font-size:34px;">YAYYYYY 💖💖💖</h1>
                <p style="font-size:22px;">
                    Countdown to Valentine’s Day 🌹
                </p>
                <div id="countdown"></div>
            </div>
        </div>
    `;

    const targetDate = new Date("February 14, 2026 00:00:00").getTime();

    setInterval(() => {
        const now = new Date().getTime();
        const diff = targetDate - now;

        const days = Math.floor(diff / (1000 * 60 * 60 * 24));
        const hours = Math.floor((diff / (1000 * 60 * 60)) % 24);
        const minutes = Math.floor((diff / (1000 * 60)) % 60);
        const seconds = Math.floor((diff / 1000) % 60);

        document.getElementById("countdown").innerHTML =
            `${days} Days ${hours} Hours ${minutes} Minutes ${seconds} Seconds 💕`;
    }, 1000);
}
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_PAGE)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)



