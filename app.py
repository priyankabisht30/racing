import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Streamlit Turbo Racer", layout="wide")

st.title("🏎️ Streamlit Turbo Racer")
st.markdown("Use **Left/Right Arrows** to steer and **Spacebar** for Nitro Boost!")

# Sidebar Controls
with st.sidebar:
    st.header("Game Settings")
    vehicle_type = st.selectbox("Select Vehicle", ["Car", "Bike"])
    environment = st.select_slider("Environment", options=["Desert", "Forest", "Night"])
    speed_mult = st.slider("Difficulty (Speed)", 1, 5, 2)

# Game Logic in HTML/JS/CSS
game_code = f"""
<div id="game-container">
    <canvas id="gameCanvas"></canvas>
    <div id="ui">
        <div id="speedometer">0 MPH</div>
    </div>
</div>

<style>
    body {{ margin: 0; overflow: hidden; background: #222; font-family: 'Courier New', monospace; }}
    #game-container {{ position: relative; width: 100%; height: 500px; border: 5px solid #444; border-radius: 10px; }}
    canvas {{ width: 100%; height: 100%; display: block; }}
    #ui {{ position: absolute; top: 10px; left: 10px; color: white; text-shadow: 2px 2px black; }}
    #speedometer {{ font-size: 24px; font-weight: bold; color: #00ff00; }}
</style>

<script>
    const canvas = document.getElementById('gameCanvas');
    const ctx = canvas.getContext('2d');
    const speedo = document.getElementById('speedometer');

    canvas.width = 800;
    canvas.height = 500;

    // Game Constants
    const env = "{environment}";
    const vehicle = "{vehicle_type}";
    const baseSpeed = {speed_mult} * 3;
    
    let player = {{ x: 400, y: 400, w: 40, h: 70, speed: baseSpeed, nitro: false }};
    let offset = 0;
    let keys = {{}};

    // Colors based on environment
    const colors = {{
        "Desert": {{ grass: "#edc9af", road: "#555", line: "#fff" }},
        "Forest": {{ grass: "#228b22", road: "#333", line: "#fff" }},
        "Night":  {{ grass: "#050505", road: "#111", line: "#444" }}
    }};

    window.addEventListener('keydown', e => keys[e.code] = true);
    window.addEventListener('keyup', e => keys[e.code] = false);

    function draw() {{
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        let c = colors[env];

        // 1. Draw Background
        ctx.fillStyle = c.grass;
        ctx.fillRect(0, 0, canvas.width, canvas.height);

        // 2. Draw Road
        ctx.fillStyle = c.road;
        ctx.beginPath();
        ctx.moveTo(200, 0); ctx.lineTo(600, 0);
        ctx.lineTo(750, 500); ctx.lineTo(50, 500);
        ctx.fill();

        // 3. Draw Animated Lines
        offset = (offset + player.speed) % 100;
        ctx.strokeStyle = c.line;
        ctx.setLineDash([40, 60]);
        ctx.lineDashOffset = -offset;
        ctx.lineWidth = 5;
        ctx.beginPath();
        ctx.moveTo(400, 0); ctx.lineTo(400, 500);
        ctx.stroke();

        // 4. Update Player
        if(keys['ArrowLeft'] && player.x > 150) player.x -= 5;
        if(keys['ArrowRight'] && player.x < 650) player.x += 5;
        if(keys['Space']) {{
            player.speed = baseSpeed * 2;
            player.nitro = true;
        }} else {{
            player.speed = baseSpeed;
            player.nitro = false;
        }}

        // 5. Draw Headlights (Night Mode)
        if(env === "Night") {{
            let gradient = ctx.createRadialGradient(player.x, player.y, 10, player.x, player.y - 200, 150);
            gradient.addColorStop(0, 'rgba(255, 255, 200, 0.5)');
            gradient.addColorStop(1, 'transparent');
            ctx.fillStyle = gradient;
            ctx.beginPath();
            ctx.moveTo(player.x, player.y);
            ctx.lineTo(player.x - 100, player.y - 300);
            ctx.lineTo(player.x + 100, player.y - 300);
            ctx.fill();
        }}

        // 6. Draw Vehicle
        ctx.fillStyle = (vehicle === "Car") ? "#ff4b4b" : "#4b4bff";
        if(player.nitro) ctx.fillStyle = "#00ffff"; // Nitro color
        
        if(vehicle === "Car") {{
            ctx.fillRect(player.x - 20, player.y, 40, 70); // Body
            ctx.fillStyle = "#000";
            ctx.fillRect(player.x - 25, player.y + 10, 5, 15); // Wheels
            ctx.fillRect(player.x + 20, player.y + 10, 5, 15);
        }} else {{
            ctx.fillRect(player.x - 10, player.y, 20, 70); // Bike slim body
        }}

        speedo.innerText = Math.round(player.speed * 10) + " MPH" + (player.nitro ? " 🔥 NITRO" : "");
        requestAnimationFrame(draw);
    }}

    draw();
</script>
"""

components.html(game_code, height=550)

st.info("💡 **Pro Tip:** If the game doesn't capture your keys, click inside the game area once.")
