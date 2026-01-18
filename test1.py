import keyboard

# --- WASD の組み合わせ → (左モーター, 右モーター, サーボ角度) ---
CONTROL_MAP = {
    "w":   (100, 100,   0),
    "a":   (  0,   0, -45),
    "s":   (-100, -100,  0),
    "d":   (  0,   0,  45),

    "wa":  ( 50, 100, -45),
    "wd":  (100,  50,  45),
    "sa":  (-50, -100, -45),
    "sd":  (-100, -50,  45),
}

def get_wasd_state():
    """押されているキーを文字列として返す（例: 'wa', 'd', ''）"""
    keys = ""
    if keyboard.is_pressed("w"): keys += "w"
    if keyboard.is_pressed("a"): keys += "a"
    if keyboard.is_pressed("s"): keys += "s"
    if keyboard.is_pressed("d"): keys += "d"
    return keys

def get_control():
    """WASD の状態から制御値を返す"""
    state = get_wasd_state()
    return CONTROL_MAP.get(state, (0, 0, 0))  # デフォルト停止

import time

while True:
    left, right, servo = get_control()
    print(f"L={left:4}  R={right:4}  Servo={servo:4}", end="\r")
    time.sleep(0.02)
