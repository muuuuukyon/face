// Aボタン：にっこり
input.onButtonPressed(Button.A, function () {
    basic.showIcon(IconNames.Happy)
})
// A+Bボタン：点滅（5回繰り返す）
input.onButtonPressed(Button.AB, function () {
    for (let index = 0; index < 5; index++) {
        basic.showIcon(IconNames.Surprised)
        // びっくり顔を表示
        basic.pause(200)
        // 0.2秒待つ
        basic.clearScreen()
        // 画面を消す
        basic.pause(200)
    }
    // 0.2秒待つ
    // 最後に元の顔に戻しておくと親切だね
    basic.showIcon(IconNames.Happy)
})
// Bボタン：かなしい
input.onButtonPressed(Button.B, function () {
    basic.showIcon(IconNames.Sad)
})
