# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Python Electronics Thunderblog
"""Grove 16x2 LCD（JHD1802・I2C 0x3E）用の最小ドライバ。

Raspberry Pi Pico 2W 講座 第6回のために自作したもので、
Seeed Studio 公式のライブラリではありません。

参考: AiP31068 データシート（Wuxi I-CORE・VER 2013-03-A3）

変更履歴:
    1.1.0 (2026-11-23) 0x80・0x40 などの数字に名前を付けた（送る値は同じ）。
                       move_to() の row は 0・1 だけにした（それ以外は ValueError）。
    1.0.0 (2026-11-07) 最初の版（第6回の撮影で使う版）。
"""

import time

from micropython import const

__all__ = ["GroveLCD"]
__version__ = "1.1.0"

# --- LCD の基本設定 ---
_DEFAULT_ADDR = const(0x3E)        # Grove 16x2 LCD の I2C アドレス
_DEFAULT_COLS = const(16)          # 1行の文字数

# --- I2C で送る1バイト目（Control Byte）: Co RS 0 0 0 0 0 0（p.12）---
_CTRL_COMMAND = const(0x80)        # Co=1・RS=0: 次のバイトは命令
_CTRL_DATA = const(0x40)           # Co=0・RS=1: 次のバイトからは文字

# --- 2バイト目で送る命令 ---
_CMD_CLEAR = const(0x01)           # 画面を消してカーソルを左上へ（1.53ms 以上かかる）
_CMD_ENTRY_RIGHT = const(0x06)     # 書くたびにカーソルを右へ進める
_CMD_DISPLAY_ON = const(0x0C)      # 表示ON・カーソルなし・点滅なし
_CMD_FUNCTION_2LINE = const(0x28)  # 2行表示・5x8ドット
_CMD_SET_DDRAM_ADDR = const(0x80)  # 書く位置を移す（下位7ビットが番地）
                                   # ※ _CTRL_COMMAND と同じ 0x80 だが、送るバイトの役割が違う

# --- 各行の左端の番地（DDRAM アドレス・p.13）---
_LINE_ADDR = (0x00, 0x40)          # 1行目は 0x00、2行目は 0x40 から

# --- 待ち時間・初期化の回数 ---
_POWER_ON_WAIT_MS = const(50)      # 電源が入ってから LCD が動けるまで待つ
_INIT_REPEAT = const(3)            # 2行表示の設定を送る回数（確実に受け取らせるため）
_INIT_WAIT_MS = const(5)           # 設定を1回送るごとに待つ
_CLEAR_WAIT_MS = const(2)          # 消去は 1.53ms 以上かかるので余裕を見て待つ


class GroveLCD:
    """Grove 16x2 LCD を I2C で動かすクラス。

    次の3種類に使えます（中身はほぼ同じ）。
        - Grove - 16 x 2 LCD (Black on Yellow)
        - Grove - 16 x 2 LCD (Black on Red)
        - Grove - 16 x 2 LCD (White on Blue)

    Args:
        i2c (machine.I2C): LCD をつないだ I2C バス。
        addr (int): LCD の I2C アドレス。初期値は 0x3E。
        cols (int): 1行の文字数。初期値は 16。
    """

    def __init__(self, i2c, addr=_DEFAULT_ADDR, cols=_DEFAULT_COLS):
        self._i2c = i2c
        self._addr = addr
        self._cols = cols
        time.sleep_ms(_POWER_ON_WAIT_MS)         # 電源が入ってから待つ
        for _ in range(_INIT_REPEAT):
            self._command(_CMD_FUNCTION_2LINE)
            time.sleep_ms(_INIT_WAIT_MS)
        self._command(_CMD_DISPLAY_ON)
        self.clear()
        self._command(_CMD_ENTRY_RIGHT)

    def _command(self, value):
        """LCD へ命令を1つ送る（クラスの中だけで使う）。

        Args:
            value (int): 送る命令（0x00〜0xFF）。
        """
        self._i2c.writeto(self._addr, bytes((_CTRL_COMMAND, value)))

    def clear(self):
        """画面を全部消して、カーソルを左上へ戻す。"""
        self._command(_CMD_CLEAR)
        time.sleep_ms(_CLEAR_WAIT_MS)            # 消去は時間がかかる

    def move_to(self, col, row):
        """次に書く位置を決める。

        Args:
            col (int): 列（左から 0〜15）。
            row (int): 行（上が 0、下が 1）。

        Raises:
            ValueError: row が 0・1 以外のとき。
        """
        # 行は2つしかないので、範囲外は分かるメッセージで止める
        if not 0 <= row < len(_LINE_ADDR):
            raise ValueError("row は 0 か 1 を指定してください: {}".format(row))
        self._command(_CMD_SET_DDRAM_ADDR | (_LINE_ADDR[row] + col))

    def write(self, text):
        """今のカーソル位置から文字を書く。

        Args:
            text (str): 表示する文字列（英数字と記号）。
        """
        for b in text.encode():
            self._i2c.writeto(self._addr, bytes((_CTRL_DATA, b)))

    def write_line(self, row, text):
        """1行を16文字にそろえて上書きする。

        短い文字列は空白で埋め、長い文字列は16文字で切るので、
        前に書いた文字が残りません。

        Args:
            row (int): 行（上が 0、下が 1）。
            text (str): 表示する文字列。
        """
        self.move_to(0, row)
        self.write(f"{text:<{self._cols}}"[: self._cols])
