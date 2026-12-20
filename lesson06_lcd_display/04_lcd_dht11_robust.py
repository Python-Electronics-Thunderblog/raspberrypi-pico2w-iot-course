from machine import I2C, Pin
import dht
import time

# grove_lcd.py は、先に Thonny で Pico 本体へ保存しておく
from grove_lcd import GroveLCD

# ── おまけ: LCD のケーブルを抜いても止まらない版 ─────────────────────
# 03_lcd_dht11.py は、LCD のケーブルを抜くと LCD へ書くところで止まります。
# この版は LCD に書けなくても計測を続け、挿し直したら表示も元に戻ります。

# ── I2C 設定 ─────────────────────────────────────────────────────────
I2C_ID = 1           # Grove I2C1 コネクタ
SCL_PIN = 7
SDA_PIN = 6
I2C_FREQ = 400_000

# ── ピン設定 ─────────────────────────────────────────────────────────
DHT11_PIN = 16       # Grove D16 コネクタ（第5回と同じ）

# ── サンプリング間隔 ─────────────────────────────────────────────────
INTERVAL_SEC = 2     # DHT11 は「1秒に1回まで」

# ── チェックサム失敗のメッセージ ─────────────────────────────────────
# MicroPython の dht ドライバは、チェックサムが合わないと
# OSError ではなく Exception("checksum error") を投げる
CHECKSUM_ERROR_MSG = "checksum error"


def connect_lcd(i2c):
    """LCD を初期化して返す。つながっていなければ None を返す。"""
    try:
        return GroveLCD(i2c)
    except OSError:
        # LCD から返事がない（ケーブルが抜けている）
        return None


def show(lcd, i2c, line0, line1):
    """LCD に2行を書く。

    LCD が抜けていても止まらないように、書けなかったら None を返します。
    次に呼ばれたときは、初期化からやり直してつなぎ直します。

    Returns:
        GroveLCD または None: 次のループで使う LCD。
    """
    if lcd is None:
        # 挿し直した LCD は電源が切れていたので、2行表示などの設定を忘れている
        # → write_line() だけでは表示されないので、初期化からやり直す
        lcd = connect_lcd(i2c)
        if lcd is None:
            return None              # まだ抜けたまま。今回は表示をあきらめる
        print("LCD につながりました")
    try:
        lcd.write_line(0, line0)
        lcd.write_line(1, line1)
    except OSError as e:
        print("LCD に書けませんでした（ケーブルが抜けた？）:", e)
        return None
    return lcd


# ── 初期化 ───────────────────────────────────────────────────────────
i2c = I2C(I2C_ID, scl=Pin(SCL_PIN), sda=Pin(SDA_PIN), freq=I2C_FREQ)
sensor = dht.DHT11(Pin(DHT11_PIN))
lcd = connect_lcd(i2c)
if lcd is None:
    print("LCD が見つかりません。計測だけ続けます")

print("DHT11 の温湿度を LCD に表示 開始（LCD を抜いても止まらない版）")
print("-" * 40)

# ── メインループ ─────────────────────────────────────────────────────
# 03 との違いは「センサーを読む」と「LCD に書く」を分けたこと
# センサーの try の中で LCD に書かないので、LCD のエラーで計測が止まらない
while True:
    # ① センサーを読んで、表示する2行を作る
    try:
        sensor.measure()
        # 「℃」は LCD で文字化けするので、英字の C で表す
        line0 = f"Temp: {sensor.temperature()} C"
        line1 = f"Humi: {sensor.humidity()} %"
        # LCD を抜いていても値が見えるよう、Shell にも出す
        print(line0, "/", line1)
    except OSError as e:
        # 読み取りに失敗したら、LCD に「Error」、Shell に理由を出す
        line0, line1 = "Error", ""
        print("センサーの読み取りに失敗しました:", e)
    except Exception as e:
        # 40ビットの最後のチェックサムが合わなかった
        # それ以外のエラーは本当のバグなので raise でそのまま止める（第5回と同じ）
        if str(e) != CHECKSUM_ERROR_MSG:
            raise
        line0, line1 = "Error", ""
        print("データが正しく届きませんでした:", e)

    # ② LCD に書く（書けなかったら lcd が None になり、次のループでつなぎ直す）
    lcd = show(lcd, i2c, line0, line1)

    time.sleep(INTERVAL_SEC)
