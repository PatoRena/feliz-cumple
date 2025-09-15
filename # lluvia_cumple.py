<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>🎉 Feliz Cumpleaños 🎂</title>
  <style>
    body {
      margin: 0;
      overflow: hidden;
      background: black;
    }
    canvas {
      display: block;
    }
  </style>
</head>
<body>
<canvas id="canvas"></canvas>
<script>
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");

canvas.width = window.innerWidth;
canvas.height = window.innerHeight;

const colors = ["#FF4C4C", "#FFD93D", "#6BCB77", "#4D96FF", "#C77DFF", "#FF9F1C"];
let texts = [];

class Message {
  constructor(x, y, speed, color) {
    this.x = x;
    this.y = y;
    this.speed = speed;
    this.color = color;
  }

  draw() {
    ctx.font = "bold 24px Arial";
    ctx.fillStyle = this.color;
    ctx.fillText("¡Feliz Cumpleaños!", this.x, this.y);
  }

  update() {
    this.y += this.speed;
    this.draw();
  }
}

function spawn() {
  let x = Math.random() * (canvas.width - 200);
  let color = colors[Math.floor(Math.random() * colors.length)];
  let speed = 2 + Math.random() * 4;
  texts.push(new Message(x, 0, speed, color));
}

function animate() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  texts.forEach((msg, index) => {
    msg.update();
    if (msg.y > canvas.height + 50) {
      texts.splice(index, 1);
    }
  });
  requestAnimationFrame(animate);
}

setInterval(spawn, 500);
animate();

window.addEventListener("resize", () => {
  canvas.width = window.innerWidth;
  canvas.height = window.innerHeight;
});
</script>
</body>
</html>

