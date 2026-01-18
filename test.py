import pygame
import time

pygame.init()
pygame.joystick.init()

joy = pygame.joystick.Joystick(0)
joy.init()

# --- モード管理 ---
power_mode = False       # アクセル2倍（前の例）
eco_mode = False         # アクセル0.5倍（○ボタン）
max_steer = 45           # ステア角度の最大値（L1/R1で変更）

def get_control():
    global power_mode, eco_mode, max_steer

    pygame.event.pump()

    # --- ボタン入力 ---
    # ×ボタン（PSコントローラーではボタン0）
    if joy.get_button(0):
        return 0, 0, 0, "BRAKE"

    # ○ボタン（ボタン1） → エコモード切替
    if joy.get_button(1):
        eco_mode = not eco_mode
        time.sleep(0.2)

    # △ボタン（ボタン2） → パワーモード切替（前の例）
    if joy.get_button(2):
        power_mode = not power_mode
        time.sleep(0.2)

    # L1（ボタン4） → ステア角度を 30° に
    if joy.get_button(4):
        max_steer = 30

    # R1（ボタン5） → ステア角度を 45° に
    if joy.get_button(5):
        max_steer = 45

    # --- スティック入力 ---
    ly = -joy.get_axis(1)  # 左スティック縦（アクセル）
    rx = joy.get_axis(2)   # 右スティック横（ステア）

    # デッドゾーン
    if abs(ly) < 0.1: ly = 0
    if abs(rx) < 0.1: rx = 0

    # アクセル（-100〜100）
    accel = ly * 100

    # --- モード適用 ---
    if power_mode:
        accel *= 2
    if eco_mode:
        accel *= 0.5

    # クリップ
    accel = max(-100, min(100, accel))
    accel = int(accel)

    # ステア角度（-max_steer〜max_steer）
    servo = int(rx * max_steer)

    # 差動計算
    left  = accel + servo
    right = accel - servo

    # クリップ
    left  = max(-100, min(100, left))
    right = max(-100, min(100, right))

    return left, right, servo, f"PM:{power_mode} ECO:{eco_mode} STEER:{max_steer}"

# --- メインループ ---
while True:
    left, right, servo, mode = get_control()
    print(f"L={left:4}  R={right:4}  Servo={servo:4}  Mode={mode}", end="\r")
    time.sleep(0.02)
