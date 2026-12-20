# Raspberry Pi Pico 2W IoT電子工作講座

このシリーズでは、Raspberry Pi Pico 2Wを使ったIoT電子工作を、基礎から実践まで段階的に学んでいきます。
動画で説明できなかった内容はブログでも解説しています。

📺 **YouTube動画シリーズ**: [こちらから視聴](https://www.youtube.com/watch?v=7xiOEnXxRmg&list=PLzmgBjgy2W0qaQ-KjHZRARttdQnfgmaw_)
📝 **ブログ（詳細解説）**: https://thunderblog.org/electronic_work/

## 👤 こんな方におすすめ

- ✓ IoTに興味があるけど何から始めればいいかわからない方
- ✓ 電子工作を始めてみたい初心者の方
- ✓ Pythonでハードウェアを動かしてみたい方
- ✓ センサーデータを活用したシステムを作りたい方
- ✓ 製造業でDXやIoT導入を検討されている方

## 🎯 シリーズ全体の構成（全12回予定）

✅ は公開済みの回です。動画とブログ記事のリンクから、各回の内容を見られます。

| 回 | 内容 | 動画 | ブログ | コード |
|---|---|---|---|---|
| **Phase 1: 環境構築編** | | | | |
| 第1回 ✅ | 準備編（機材紹介・購入ガイド） | [YouTube](https://youtu.be/7xiOEnXxRmg) | [記事](https://thunderblog.org/electronic_work/raspberrypi-pico2w-iot-intro-setup) | — |
| 第2回 ✅ | 環境構築＆Lチカ | [YouTube](https://youtu.be/OkLp90YZhvI) | [記事](https://thunderblog.org/electronic_work/raspberrypi-pico2w-iot-blink-led) | `lesson02_set_up/` |
| 第3回 ✅ | ボタンでLED制御 | [YouTube](https://youtu.be/gZcQWe1X1FU) | [記事](https://thunderblog.org/electronic_work/raspberrypi-pico2w-iot-button-led) | `lesson03_switch/` |
| **Phase 2: センサー編** | | | | |
| 第4回 ✅ | 照度センサー（ADC・PWM） | [YouTube](https://youtu.be/gcrRGOuDVOM) | [記事](https://thunderblog.org/electronic_work/raspberrypi-pico2w-iot-light-sensor) | `lesson04_light_sensor/` |
| 第5回 ✅ | 温度湿度センサー（DHT11・CSV保存） | [YouTube](https://youtu.be/i_RjBGsENLY) | [記事](https://thunderblog.org/electronic_work/raspberrypi-pico2w-iot-dht11) | `lesson05_temp_humidity/` |
| 第6回 ✅ | LCDに表示（I2C） | [YouTube](https://youtu.be/dmSD5IhTokI) | [記事](https://thunderblog.org/electronic_work/raspberrypi-pico2w-iot-lcd-i2c) | `lesson06_lcd_display/` |
| **Phase 3: Wi-Fi・IoT編** | | | | |
| 第7回 | Wi-Fi接続（温湿度をスマホのブラウザで見る） | 準備中 | 準備中 | — |
| 第8回 | Webサーバー（自動更新・スマホからLED操作など） | — | — | — |
| 第9回 | クラウド連携（Ambient） | — | — | — |
| **Phase 4: データ分析編** | | | | |
| 第10回 | Pythonでデータ分析 | — | — | — |
| 第11回 | スプレッドシートでデータ分析 | — | — | — |
| **Phase 5: 総まとめ編** | | | | |
| 第12回 | 実践プロジェクト（環境モニタリングシステム完成） | — | — | — |

## 📂 サンプルコード一覧

| ファイル | 内容 |
|---|---|
| `lesson02_set_up/main.py` | Lチカ（LED点滅）基本プログラム |
| `lesson03_switch/01_button_led_basic.py` | ボタンを押している間だけLEDを点灯 |
| `lesson03_switch/02_button_led_advance.py` | ボタンでLED ON/OFF切り替え（debounce・押下カウンター付き） |
| `lesson04_light_sensor/01_adc_serial.py` | 照度センサーの値をADCで読み取り、シェルに表示 |
| `lesson04_light_sensor/02_threshold_led.py` | しきい値で判定し、暗くなったらLEDを点灯 |
| `lesson04_light_sensor/03_pwm_dimming.py` | 暗さに合わせてLEDの明るさをPWMでなめらかに調光 |
| `lesson05_temp_humidity/01_dht11_read.py` | 温湿度センサーDHT11で温度と湿度を1回読み取る |
| `lesson05_temp_humidity/02_dht11_loop.py` | 2秒ごとに温度と湿度を読み取り続ける |
| `lesson05_temp_humidity/03_dht11_logger.py` | 読み取りに失敗しても止まらない連続読み取り（try/except） |
| `lesson05_temp_humidity/04_dht11_csv.py` | 温度と湿度をPico本体にCSVファイルで保存（PCへダウンロードしてGoogleスプレッドシートで開ける） |
| `lesson06_lcd_display/grove_lcd.py` | Grove 16x2 LCD 用の自作ドライバ（先にPico本体へ保存して使う） |
| `lesson06_lcd_display/01_i2c_scan.py` | I2Cスキャンで、つながっている相手のアドレスを調べる |
| `lesson06_lcd_display/02_lcd_hello.py` | LCDに文字と数字を表示し、最後に画面を消す |
| `lesson06_lcd_display/03_lcd_dht11.py` | 温湿度センサーDHT11の値を2秒ごとにLCDへ表示 |
| `lesson06_lcd_display/04_lcd_dht11_robust.py` | おまけ: 03 を、LCDのケーブルを抜いても止まらず、挿し直すと表示が戻るようにした版 |

## 🛠 必要な準備物

### ハードウェア

- ✅ **Raspberry Pi Pico 2W 本体**（ピンヘッダ付き推奨）
  - ※技適取得済み製品を選んでください
  - 推奨購入先: KSY、スイッチサイエンス（日本正規代理店）
  - [スイッチサイエンス（Raspberry Pi Pico 2W ピンヘッダ付き）](https://www.switch-science.com/products/10258)

- ✅ **Groveスターターキット（Raspberry Pi Pico用）**（推奨）
  - [スイッチサイエンス（Groveスターターキット Raspberry Pi Pico用）](https://www.switch-science.com/products/7103)

- ✅ **USB A-micro Bケーブル**（データ通信対応）
  - [USB A - USB micro Bケーブル Amazonベーシック 0.9m](https://amzn.to/4qPY5Pi)

- ✅ **パソコン**（Windows / Mac / Linux）

### ソフトウェア（動画で一緒に準備します）

- ✅ Thonny IDE（統合開発環境）
- ✅ MicroPython（組み込み向けPython実行環境）

## 💡 おすすめの学習の進め方

1. 動画で全体の概要と流れを理解する
2. ブログで詳細な手順やコードの意味を確認する
3. GitHubからコードをダウンロードして試す
4. 実際に自分の手で回路を組んで動かしてみる
5. わからないことはコメント欄などで質問する

このサイクルを回すことで、確実にスキルが身につきます！

## 📖 学習サポート

- 🌐 **ブログ（詳細解説）**: https://thunderblog.org/
- 💻 **GitHub（サンプルコード）**: https://github.com/Python-Electronics-Thunderblog/raspberrypi-pico2w-iot-course
- 📧 **質問・お問い合わせ**: YouTubeのコメント欄にご質問ください！

## 📌 関連リンク

- [Raspberry Pi公式](https://www.raspberrypi.com/)
- [スイッチサイエンス](https://www.switch-science.com/)
- [KSY](https://raspberry-pi.ksyic.com/)


---

一緒に学んで、楽しんでいきましょう！
