from flask import Flask
import os

app = Flask(__name__)

# Find the exact folder path so Windows doesn't get lost
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATE_FILE = os.path.join(BASE_DIR, "ac_state.txt")

def get_ac_state():
    if not os.path.exists(STATE_FILE):
        with open(STATE_FILE, "w") as f:
            f.write("OFF")
        return "OFF"
    
    with open(STATE_FILE, "r") as f:
        return f.read().strip()

def save_ac_state(state):
    with open(STATE_FILE, "w") as f:
        f.write(state)

@app.route("/")
def toggle_ac():
    current_status = get_ac_state()
    
    if current_status == "ON":
        message = "Scan detected: turn off ac"
        next_status = "OFF"
    else:
        message = "Scan detected: turn on ac"
        next_status = "ON"
    
    save_ac_state(next_status)
    
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <style>
            body {{ 
                font-family: system-ui, -apple-system, sans-serif; 
                display: flex; 
                justify-content: center; 
                align-items: center; 
                height: 100vh; 
                margin: 0; 
                background-color: #0f172a; 
                color: #f8fafc; 
            }}
            .box {{ 
                padding: 40px; 
                border-radius: 24px; 
                background: #1e293b; 
                text-align: center; 
                border: 1px solid #334155;
                box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.3);
            }}
            h1 {{ font-size: 26px; margin: 0; font-weight: 600; letter-spacing: -0.5px; }}
        </style>
    </head>
    <body>
        <div class="box"><h1>{message}</h1></div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)