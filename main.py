# Aボタン：にっこり
def on_button_pressed_a():
    basic.show_icon(IconNames.HAPPY)
input.on_button_pressed(Button.A, on_button_pressed_a)

# Bボタン：かなしい
def on_button_pressed_b():
    basic.show_icon(IconNames.SAD)
input.on_button_pressed(Button.B, on_button_pressed_b)

# A+Bボタン：点滅（5回繰り返す）
def on_button_pressed_ab():
    for i in range(5):
        basic.show_icon(IconNames.SURPRISED) # びっくり顔を表示
        basic.pause(200)                     # 0.2秒待つ
        basic.clear_screen()                 # 画面を消す
        basic.pause(200)                     # 0.2秒待つ
    # 最後に元の顔に戻しておくと親切だね
    basic.show_icon(IconNames.HAPPY)

input.on_button_pressed(Button.AB, on_button_pressed_ab)
