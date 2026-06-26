from flask import Flask
import datetime
import os

app = Flask(__name__)
request_count = 0

@app.route('/')
def home():
    global request_count
    request_count += 1
    instance = os.environ.get('INSTANCE_ID', 'Unknown')
    current_time = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    return f'''
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Focus Timer</title>
  <style>
    body {{
      font-family: sans-serif;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      height: 100vh;
      margin: 0;
      background: #f5f5f5;
    }}
    h1 {{ font-size: 1.2rem; color: #555; margin-bottom: 0.5rem; }}
    .meta {{ font-size: 0.8rem; color: #999; margin-bottom: 1.5rem; text-align: center; line-height: 1.6; }}
    #timer {{
      font-size: 5rem;
      font-weight: bold;
      color: #222;
      margin-bottom: 2rem;
    }}
    .buttons {{ display: flex; gap: 1rem; }}
    button {{
      padding: 0.6rem 1.4rem;
      font-size: 1rem;
      border: none;
      border-radius: 8px;
      cursor: pointer;
      background: #222;
      color: #fff;
    }}
    button:hover {{ background: #444; }}
    #reset {{ background: #ccc; color: #222; }}
    #reset:hover {{ background: #aaa; }}
    .modes {{ display: flex; gap: 0.5rem; margin-bottom: 1.5rem; }}
    .mode {{
      padding: 0.4rem 1rem;
      border: 1px solid #ccc;
      border-radius: 20px;
      cursor: pointer;
      font-size: 0.9rem;
      background: #fff;
    }}
    .mode.active {{ background: #222; color: #fff; border-color: #222; }}
  </style>
</head>
<body>

  <h1 id="label">Focus</h1>
  <div class="meta">
    Instance: {instance} &nbsp;|&nbsp;
    Server time: {current_time} &nbsp;|&nbsp;
    Requests: {request_count}
  </div>

  <div id="timer">25:00</div>

  <div class="modes">
    <span class="mode active" onclick="setMode(25, 'Focus', this)">Focus</span>
    <span class="mode" onclick="setMode(5, 'Short Break', this)">Short Break</span>
    <span class="mode" onclick="setMode(15, 'Long Break', this)">Long Break</span>
  </div>

  <div class="buttons">
    <button onclick="toggle()" id="startBtn">Start</button>
    <button onclick="reset()" id="reset">Reset</button>
  </div>

  <script>
    let total = 25 * 60;
    let remaining = total;
    let running = false;
    let interval = null;

    function display(secs) {{
      const m = Math.floor(secs / 60).toString().padStart(2, '0');
      const s = (secs % 60).toString().padStart(2, '0');
      document.getElementById('timer').textContent = m + ':' + s;
    }}

    function toggle() {{
      if (running) {{
        clearInterval(interval);
        running = false;
        document.getElementById('startBtn').textContent = 'Start';
      }} else {{
        running = true;
        document.getElementById('startBtn').textContent = 'Pause';
        interval = setInterval(() => {{
          remaining--;
          display(remaining);
          if (remaining <= 0) {{
            clearInterval(interval);
            running = false;
            document.getElementById('startBtn').textContent = 'Start';
            alert('Time is up!');
          }}
        }}, 1000);
      }}
    }}

    function reset() {{
      clearInterval(interval);
      running = false;
      remaining = total;
      display(remaining);
      document.getElementById('startBtn').textContent = 'Start';
    }}

    function setMode(mins, label, el) {{
      clearInterval(interval);
      running = false;
      total = mins * 60;
      remaining = total;
      display(remaining);
      document.getElementById('label').textContent = label;
      document.getElementById('startBtn').textContent = 'Start';
      document.querySelectorAll('.mode').forEach(m => m.classList.remove('active'));
      el.classList.add('active');
    }}

    display(remaining);
  </script>

</body>
</html>
'''

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5001))
    app.run(host='0.0.0.0', port=port)