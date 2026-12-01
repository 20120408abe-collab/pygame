#! src="https://pygame-web.github.io/cdn/0.9.3/pythons.js" data-os="fs,snd,gui"
# ↑1行目はブラウザ版 (pygbag --html) の設定です。パソコンで遊ぶときは関係ありません。消さないでください。
"""
Animal Block Remove (Python + pygame)  ブラウザ版にも対応

実行方法 (パソコンで遊ぶ):
    pip install pygame
    python main.py

ブラウザ版を作る (pygbag):
    このファイル main.py と font.ttf を、1つのフォルダ (例: AnimalBlockRemove) に入れる。
    そのフォルダの「1つ上」のフォルダで、次のように打つ。
        pip install pygbag
        pygbag AnimalBlockRemove              ← ブラウザで http://localhost:8000 を開いて試す
        pygbag --archive AnimalBlockRemove    ← itch.io にアップロードする build/web.zip ができる
    ブラウザ版では、ランキングはそのブラウザの中 (localStorage) に保存されます。

画面の流れ:
    タイトル → レベルえらび → スタート画面 → ゲーム(制限時間2分) → 結果
             → (ランクインしたら) 名前入力 → ランキング
    タイトル → チュートリアル(操作を1つずつ練習)
    タイトル → ランキング

ゲーム中の操作 (矢印キーのかわりに、左手の A D W S X C でも遊べます):
    ← → / A D  : 左右移動 (押しっぱなしで続けて動く)
    ↑ / W X    : 回転
    ↓ / S      : はやく落とす (押しっぱなしで続けて落ちる)
    ↓↓ / SS    : すばやく2回押すと一気に落とす (ハードドロップ)
                 3回にしたいときは HARD_DROP_TAPS = 3 にする
    Space / C  : ホールド
    (キーの割り当ては KEY_ACTIONS で変えられます)
    P        : 一時停止
    Esc      : タイトルにもどる

マウス:
    メニュー・ボタン・ランキングのタブなどは、マウスでクリックしても選べます
    (マウスをのせるとカーソルが動き、クリックで決定)。ゲーム中は「P ：一時停止」をクリックで一時停止。

レベル (ゲームスタートのあとにえらぶ):
    レベル1 かんたん   : いつものルール
    レベル2 ふつう     : ばくだんが落ちてくる (動かしているブロックにあたると減点)
    レベル3 むずかしい : ばくだんがレベル2よりたくさん落ちてくる。
                         ボーナス中もブロックはふつうの形
    レベル4 鬼         : レベル3で ONI_UNLOCK_SCORE 点 (20000点) 以上とると遊べる。
                         のこり時間が1.5倍の速さでへり、ばくだんは数が多くて落ちるのも速い。
                         ボーナス (虹色) は、のこり1分を切ってからランダムなときに落ちてくる。
                         ボーナスは30秒で、その間もブロックはふつうの形。
    ボーナス中は、どのレベルでもつぎのボーナス (虹色) は落ちてこない。
    レベル2〜4 は、ボーナス中とボーナスのあとしばらく (40〜70秒のどこか。毎回ランダム) は
    つぎのボーナス (虹色) が落ちてこない。ボーナス中は ばくだんストップ (緑) も落ちてこない
    ばくだんは上から5行目 (BOMB_START_ROW) に「！」で知らせてからあらわれます。
    あらわれた直後 (火がついていない間) はあたっても効きません。
    積み終わったブロックや床に落ちても何も起きません。
    爆弾の数や減点は DIFFICULTY と BOMB_PENALTY で変えられます。

点数:
    のこり1分と30秒になると、ステージの左上に「あと1分！」「あと30秒！」と出ます。
    1列 100点 (2列 300・3列 500・4列 800) × スピード
    2列いじょういっしょに消すと、さらにボーナス (2列 +300・3列 +800・4列 +1500)
    十字そろい 1000点 (同じ動物で ＋ の形。ななめにも同じ動物があるかたまりは十字にしない。
                       いま置いたブロックが入っている十字だけ数える)

ランキング:
    レベルごとに10位まで、ゲームと同じフォルダの ranking.json に保存されます。
    ランクインすると、名前をキーボードで入れられます。
    ひらがな・カタカナ・漢字変換もOK (ふだん使っている日本語入力をオンにして打つ)。
    ランキング画面では ← → でレベル1〜4のランキングを切りかえて見られます。
    タイトルの「データリセット」で、鬼レベルのロックやランキングをもとにもどせます。

とくしゅアイテム (ゲーム中に上から落ちてくるキャラクター):
    いま動かしているブロックでキャッチすると効果が出ます。
    積み終わったブロックや床に落ちたら、効果なしで消えます。
        グレー : スコア +500
        赤     : のこり時間 +5秒
        黄色   : のこり時間 +10秒
        青     : のこり時間 +20秒
        緑     : ばくだんストップ (15秒間 爆弾が消える。爆弾が出るレベルだけ)
        虹色   : ボーナスタイム 1分 (キャラはロボット。その間のこり時間がへらない。爆弾も落ちてこない。
                 レベル1・2 はブロックが3つ・1つの小さいブロックになる。動物は3しゅるい)
    キャラクターの絵・効果音・BGM はすべてこのプログラムの中で作っているので、
    著作権の心配はありません (assets フォルダに入れた画像はのぞく)。

画像を使う場合 (なくても動きます):
    このファイルと同じ場所に「assets」フォルダを作り、次の名前で画像を入れてください。
    見つからない画像は、今までどおりドット絵で表示されます。

        assets/rabbit.png     うさぎ (I)
        assets/chick.png      ひよこ (O)
        assets/cat.png        ねこ   (T)
        assets/frog.png       かえる (S)
        assets/pig.png        ぶた   (Z)
        assets/bear.png       くま   (J)
        assets/dog.png        いぬ   (L)
        assets/title_bg.png   タイトル画面の背景
        assets/title_cat.png  タイトル画面・チュートリアル最後の大きな絵
        assets/bonus_chara.png  ボーナスタイム (虹色アイテム) のロボット
                                (ないときはロボットのドット絵になります)

    ブロックは 30×30 ピクセルに縮小されるので、
    背景が透明で輪郭のはっきりした PNG がおすすめです。
    フリー素材は各サイトの利用規約(クレジット表記・商用利用など)を確認してください。

日本語が文字化けする場合:
    日本語フォント(.ttf / .ttc / .otf)を「font.ttf」という名前で
    このファイルと同じフォルダに置いてください。
"""
import asyncio
import json
import math
import os
import random
import sys
import time
try:
    from array import array     # 効果音を作るのに使う (ないときは音なしで遊べる)
except ImportError:
    array = None

import pygame

# ブラウザ (pygbag) の中で動いているか
WEB = sys.platform == "emscripten"
# ブラウザ版で音を使うか。ブラウザによっては、音の準備でページが止まることがある。
# もしキーを押したとたんに止まるなら False にする (音なしで遊べる)
WEB_SOUND = True
HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.getcwd()

# ================= 設定 =================
CELL = 30                     # 1マスのピクセル数
COLS, ROWS = 10, 20           # 盤面サイズ
SIDE = 260                    # 右側パネルの幅
BOARD_W = COLS * CELL
WIDTH = BOARD_W + SIDE
HEIGHT = ROWS * CELL
FPS = 60

TIME_LIMIT_MS = 120 * 1000    # 制限時間 (1人2分)
# のこり時間がこれを切ったときに、ステージの左上に知らせる (ミリ秒, 表示する文字)
TIME_CALLS = [(60 * 1000, "あと1分！"), (30 * 1000, "あと30秒！")]
TIME_CALL_MS = 2600           # 知らせを出しておく時間

BG = (18, 18, 28)
GRID = (40, 40, 55)
PANEL = (28, 28, 42)
TEXT = (235, 235, 235)
SUB = (150, 150, 175)
ACCENT = (255, 210, 90)
GOOD = (120, 230, 120)
WARN = (255, 90, 90)

# ミノごとの色 (動物に合わせた色)
COLORS = {
    "I": (90, 210, 240),    # うさぎ
    "O": (250, 220, 40),    # ひよこ
    "T": (170, 120, 230),   # ねこ
    "S": (90, 200, 80),     # かえる
    "Z": (250, 160, 190),   # ぶた
    "J": (170, 110, 60),    # くま
    "L": (240, 160, 70),    # いぬ
}
KINDS = list(COLORS.keys())

# ================= 画像ファイル =================
ASSET_DIR = os.path.join(HERE, "assets")
IMAGE_FILES = {
    "I": "rabbit.png",
    "O": "chick.png",
    "T": "cat.png",
    "S": "frog.png",
    "Z": "pig.png",
    "J": "bear.png",
    "L": "dog.png",
}
TITLE_BG_FILE = "title_bg.png"
TITLE_CAT_FILE = "title_cat.png"
BONUS_CHARA_FILE = "bonus_chara.png"    # ボーナスタイム (虹色アイテム) のロボット

# ================= ドット絵 =================
# B=体の色  k=黒  w=白  p=ピンク  n=濃いピンク  o=オレンジ  m=薄い茶  .=背景
ANIMALS = {
    "T": [  # ねこ
        "..........",
        ".B......B.",
        ".BB....BB.",
        ".BBBBBBBB.",
        ".BkBBBBkB.",
        ".BBBBBBBB.",
        ".BBBppBBB.",
        ".BBkBBkBB.",
        "..BBBBBB..",
        "..........",
    ],
    "L": [  # いぬ
        "..........",
        ".kBBBBBBk.",
        "kkBBBBBBkk",
        "kkBkBBkBkk",
        "kkBBBBBBkk",
        ".kBBkkBBk.",
        "..BBkkBB..",
        "..BBppBB..",
        "...BBBB...",
        "..........",
    ],
    "I": [  # うさぎ
        "..B....B..",
        "..Bp..pB..",
        "..Bp..pB..",
        "..BB..BB..",
        ".BBBBBBBB.",
        ".BkBBBBkB.",
        ".BBBppBBB.",
        ".BBBkkBBB.",
        "..BBBBBB..",
        "..........",
    ],
    "J": [  # くま
        "..........",
        ".BBB..BBB.",
        ".BmBBBBmB.",
        "..BBBBBB..",
        ".BBkBBkBB.",
        ".BBBmmBBB.",
        ".BBmkkmBB.",
        ".BBBmmBBB.",
        "..BBBBBB..",
        "..........",
    ],
    "Z": [  # ぶた
        "..........",
        ".BB....BB.",
        ".BBBBBBBB.",
        ".BkBBBBkB.",
        ".BBBBBBBB.",
        ".BBnnnnBB.",
        ".BBnknkBB.",
        ".BBnnnnBB.",
        "..BBBBBB..",
        "..........",
    ],
    "S": [  # かえる
        "..........",
        ".www..www.",
        ".wkwBBwkw.",
        ".BBBBBBBB.",
        ".BBBBBBBB.",
        ".BkBBBBkB.",
        ".BBkkkkBB.",
        ".BBBBBBBB.",
        "..BBBBBB..",
        "..........",
    ],
    "O": [  # ひよこ
        "....B.....",
        "...BB.....",
        "..BBBBBB..",
        ".BBBBBBBB.",
        ".BkBBBBkB.",
        ".BBBooBBB.",
        ".BBBooBBB.",
        ".BBBBBBBB.",
        "..BBBBBB..",
        "..........",
    ],
}

# タイトル画面の大きな猫 (16x14)
BIG_CAT = [
    "..k..........k..",
    ".kBk........kBk.",
    ".kBBk......kBBk.",
    ".kBpBkkkkkkBpBk.",
    ".kBBBBBBBBBBBBk.",
    "kBBBBBBBBBBBBBBk",
    "kBBkkBBBBBBkkBBk",
    "kBBkwBBBBBBkwBBk",
    "kBBBBBBBBBBBBBBk",
    "kBpBBBBnnBBBBpBk",
    "kBBBBBkBBkBBBBBk",
    ".kBBBBBkkBBBBBk.",
    "..kkBBBBBBBBkk..",
    "....kkkkkkkk....",
]

PALETTE = {
    "s": (255, 240, 150),   # アイテムキャラの頭の星
    "k": (35, 30, 30),
    "w": (255, 255, 255),
    "p": (255, 150, 180),
    "n": (225, 95, 135),
    "o": (255, 130, 20),
    "m": (235, 205, 165),
}

# ================= ミノの形 =================
SHAPES = {
    "I": [(0, 1), (1, 1), (2, 1), (3, 1)],
    "O": [(1, 0), (2, 0), (1, 1), (2, 1)],
    "T": [(1, 0), (0, 1), (1, 1), (2, 1)],
    "S": [(1, 0), (2, 0), (0, 1), (1, 1)],
    "Z": [(0, 0), (1, 0), (1, 1), (2, 1)],
    "J": [(0, 0), (0, 1), (1, 1), (2, 1)],
    "L": [(2, 0), (0, 1), (1, 1), (2, 1)],
    # ボーナスタイム中だけ出る小さいブロック (十字を作りやすい)
    "I3": [(0, 1), (1, 1), (2, 1)],     # 3つまっすぐ
    "V3": [(0, 0), (0, 1), (1, 1)],     # 3つでカギの形
    "DOT": [(1, 1)],                    # 1つだけ
}
BOX = {"I": 4, "O": 4}  # それ以外は 3x3 の枠で回転
NO_ROTATE = ("O", "DOT")
KICKS = [(0, 0), (-1, 0), (1, 0), (0, -1), (-2, 0), (2, 0)]  # 簡易ウォールキック
LINE_SCORES = [0, 100, 300, 500, 800]
# 2れつ以上をいっしょに消したときに、LINE_SCORES とは別にもらえるボーナス
MULTI_LINE_BONUS = {2: 300, 3: 800, 4: 1500}
CROSS_SCORE = 1000      # 同じ動物が十字 (＋の形) にそろったときの点数
# ボーナスタイム中に出るブロックの形と出やすさ
BONUS_SHAPES = {"I3": 4, "V3": 4, "DOT": 3}
BONUS_ANIMALS = 3       # ボーナス中に出てくる動物のしゅるいの数 (ボーナスごとにランダムに決まる)

# ================= 操作 =================
HARD_DROP_TAPS = 2      # ↓ をすばやく何回押すとハードドロップか (3 にすると3回)
TAP_WINDOW_MS = 300     # 「すばやく」とみなす時間 (この時間内に押せば連続とみなす)
REPEAT_DELAY_MS = 170   # 押しっぱなしにしたとき、くり返しが始まるまでの時間
REPEAT_RATE_MS = 50     # 押しっぱなしのくり返しの間隔

# キーと操作の対応。矢印キー・SPACE に加えて、左手だけでも遊べるように
# A D (いどう)・W X (かいてん)・S (はやく落とす / SS で一気に落とす)・C (ホールド) も使える
KEY_ACTIONS = {
    pygame.K_LEFT: "left",    pygame.K_a: "left",
    pygame.K_RIGHT: "right",  pygame.K_d: "right",
    pygame.K_UP: "rotate",    pygame.K_w: "rotate", pygame.K_x: "rotate",
    pygame.K_DOWN: "down",    pygame.K_s: "down",
    pygame.K_SPACE: "hold",   pygame.K_c: "hold",
}
# 画面に出す操作説明 (ゲーム中の右パネル)
HELP_LINES = [
    "← → / A D ：いどう",
    "↑ / W X ：かいてん",
    "↓ / S ：はやく落とす",
    "↓" * HARD_DROP_TAPS + " / " + "S" * HARD_DROP_TAPS + " ：一気に落とす",
    "SPACE / C ：ホールド",
    "P ：一時停止",
    "ESC ：タイトルへ",
]

# ================= とくしゅアイテム (落ちてくるキャラクター) =================
ITEM_SCORE = 500                    # グレー: スコアボーナスの点数
BONUS_MS = 60 * 1000                # 虹色: ボーナスタイム (のこり時間がへらない) の長さ
ITEM_FIRST_MS = 8000                # ゲーム開始から最初のアイテムまで
ITEM_INTERVAL_MS = (10000, 18000)   # つぎのアイテムまでの間隔 (この間でランダム)
ITEM_SPEED = 70                     # 落ちる速さ (ピクセル/秒)
ITEM_PX = 3                         # キャラのドット1つの大きさ

# weight は出やすさ (大きいほどよく出る)
ITEM_TYPES = {
    "gray":    {"color": (165, 165, 175), "weight": 35, "label": f"+{ITEM_SCORE}",
                "title": f"スコア +{ITEM_SCORE}", "sub": "点数がふえる"},
    "red":     {"color": (235, 70, 70), "weight": 25, "sec": 5, "label": "+5秒",
                "title": "時間 +5秒", "sub": "のこり時間がふえる"},
    "yellow":  {"color": (245, 210, 40), "weight": 18, "sec": 10, "label": "+10秒",
                "title": "時間 +10秒", "sub": "のこり時間がふえる"},
    "blue":    {"color": (70, 130, 245), "weight": 12, "sec": 20, "label": "+20秒",
                "title": "時間 +20秒", "sub": "のこり時間がふえる"},
    # green は爆弾が出るレベル (2〜4) だけで落ちてくる
    "green":   {"color": (80, 215, 130), "weight": 15, "label": "ストップ", "bombs_only": True,
                "title": "ばくだんストップ", "sub": "15秒 ばくだんが消える"},
    "rainbow": {"color": None, "weight": 10, "label": "ボーナス",          # None = 虹色
                "title": "ボーナスタイム", "sub": "1分 時間がへらない・ばくだんなし！"},
}
BOMB_STOP_MS = 15 * 1000            # green: 爆弾が出なくなる時間

# このゲームのオリジナルキャラクター (頭に星のついたまんまるな子)
# アイテムとして落ちてくるほか、盤面の後ろにシルエットで大きく表示する
ITEM_ART = [
    ".....ss.....",
    "....ssss....",
    ".....BB.....",
    "...BBBBBB...",
    "..BBBBBBBB..",
    ".BBwkBBwkBB.",
    ".BBkkBBkkBB.",
    ".BBBBBBBBBB.",
    ".BpBBkkBBpB.",
    "..BBBBBBBB..",
    "..BB....BB..",
    "............",
]

# ボーナスタイム (虹色アイテム) のキャラクター: ロボット
# assets/bonus_chara.png があればその画像を、なければこのドット絵を使う
# B=体の色  k=黒  w=白  d=こげ茶  y=黄緑
ROBOT_ART = [
    ".BBB....BBB.",
    ".wkw....wkw.",
    ".www.kk.www.",
    ".....kk.....",
    "..BBBBBBBB..",
    "..BBddyyBB..",
    ".BBBddyyBBB.",
    "B.BByyddBB.B",
    "B.BByyddBB.B",
    "B.BBBBBBBB.B",
    "B..........B",
    "BB........BB",
]
ROBOT_PALETTE = {"B": (60, 165, 180), "k": (35, 30, 30), "w": (255, 255, 255),
                 "d": (70, 50, 30), "y": (190, 195, 45)}

# ================= 難易度 (レベル1〜4) =================
BOMB_PENALTY = 300      # 爆弾が動かしているブロックにあたったときに減る点数 (ふつうのとき)
BOMB_WARN_MS = 1000     # 爆弾が出てくる前に「！」で知らせる時間
BOMB_START_ROW = 5      # 爆弾は上から何行目にあらわれるか (1〜4行目には出てこない)
BOMB_START_Y = (BOMB_START_ROW - 1) * CELL
BOMB_ARM_Y = BOMB_START_Y + CELL    # ここより下に来てから効くようになる (あらわれた直後は効かない)
ONI_UNLOCK_SCORE = 20000  # レベル3でこの点数以上を取ると、鬼レベルがあそべるようになる

# bomb_first: ゲーム開始から最初の爆弾まで (ミリ秒)
# bomb_interval: つぎの爆弾までの間隔 (この間でランダム)
# bomb_max: 同時に落ちてくる爆弾の数の上限 (0 なら爆弾なし)
# time_scale: のこり時間のへる速さ (1.5 なら1.5倍の速さでへる。2分が80秒でおわる)
# locked: 最初はえらべない (ONI_UNLOCK_SCORE でかいほう)
# bomb_speed: 爆弾の落ちる速さ (ピクセル/秒。書かなければ ITEM_SPEED と同じ)
# bonus_small: False にすると、ボーナス中もブロックはふつうの形のまま
# bonus_cooldown: (いちばん短い, いちばん長い)。ボーナスがおわってから、つぎの虹色 (ボーナス) が
#                 落ちてくるまでの時間。この間でランダムに決まる。ボーナス中も虹色は落ちてこない
# bonus_ms: ボーナスタイムの長さ (書かなければ BONUS_MS と同じ1分)
# bonus_after: のこり時間がこれを切るまで虹色は落ちてこない。
#              切ったあと、ランダムなときに1回かならず虹色が落ちてくる
DIFFICULTY = {
    1: {"name": "かんたん", "color": (120, 230, 120), "desc": "いつものルール",
        "bomb_max": 0},
    2: {"name": "ふつう", "color": (255, 210, 90), "desc": "ばくだんが落ちてくる！",
        "bomb_max": 1, "bomb_first": 6000, "bomb_interval": (3000, 6000),
        "bonus_cooldown": (40 * 1000, 70 * 1000)},
    3: {"name": "むずかしい", "color": (255, 90, 90), "desc": "ばくだんがたくさん！",
        "bomb_max": 2, "bomb_first": 2000, "bomb_interval": (2000, 4000),
        "bonus_small": False, "bonus_cooldown": (40 * 1000, 70 * 1000)},
    # 鬼: 時間が1.5倍の速さでへる。爆弾は数が多く、落ちるのも速い。
    #     ボーナスで点が取れすぎないように、ボーナス中もブロックはふつうの形で、
    #     ボーナスがおわったら、しばらく虹色 (ボーナス) は落ちてこない
    4: {"name": "鬼", "color": (200, 110, 255), "desc": "時間1.5倍速＆ばくだんが速い！",
        "bomb_max": 3, "bomb_first": 3000, "bomb_interval": (1500, 3500), "bomb_speed": 120,
        "bonus_small": False, "bonus_cooldown": (40 * 1000, 70 * 1000),
        "bonus_ms": 30 * 1000, "bonus_after": 60 * 1000,
        "time_scale": 1.5, "locked": True},
}

# 爆弾のドット絵 (どこにでもある丸い爆弾の形。f=導火線  s=火花)
BOMB_ART = [
    ".........s..",
    "........fs..",
    ".......f....",
    ".....gg.....",
    "...kkkkkk...",
    "..kkkkkkkk..",
    ".kkwwkkkkkk.",
    ".kwwkkkkkkk.",
    ".kkkkkkkkkk.",
    ".kkkkkkkkkk.",
    "..kkkkkkkk..",
    "...kkkkkk...",
]


# ================= 日本語フォント =================
FONT_FILES = [
    "font.ttf",  # 同じフォルダに置いたフォントを最優先
    "C:/Windows/Fonts/meiryo.ttc",
    "C:/Windows/Fonts/YuGothM.ttc",
    "C:/Windows/Fonts/msgothic.ttc",
    "/System/Library/Fonts/ヒラギノ角ゴシック W6.ttc",
    "/System/Library/Fonts/ヒラギノ角ゴシック W4.ttc",
    "/System/Library/Fonts/Hiragino Sans GB.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
]
FONT_NAMES = ["meiryo", "yugothic", "msgothic", "hiraginosans", "notosanscjkjp", "ipagothic"]


def find_jp_font():
    # ゲームと同じフォルダの font.ttf を最優先 (ブラウザ版はこれがないと日本語が出ない)
    for base in (HERE, os.getcwd()):
        full = os.path.join(base, "font.ttf")
        if os.path.exists(full):
            return full
    for path in FONT_FILES:
        if os.path.isabs(path) and os.path.exists(path):
            return path
    for name in FONT_NAMES:
        path = pygame.font.match_font(name)
        if path:
            return path
    return None


def make_font(path, size):
    if path:
        return pygame.font.Font(path, size)
    return pygame.font.SysFont(None, size)


# ================= ミノ・ゲームロジック =================
class Piece:
    def __init__(self, kind, shape=None):
        self.kind = kind                # 動物 (色と絵)
        self.shape = shape or kind      # 形 (ふつうは動物と同じ。ボーナス中は I3 などになる)
        self.cells = list(SHAPES[self.shape])
        self.x = COLS // 2 - 2
        self.y = 0

    def blocks(self, cells=None, x=None, y=None):
        cells = self.cells if cells is None else cells
        x = self.x if x is None else x
        y = self.y if y is None else y
        return [(x + cx, y + cy) for cx, cy in cells]

    def rotated(self, clockwise=True):
        if self.shape in NO_ROTATE:
            return list(self.cells)
        n = BOX.get(self.shape, 3)
        if clockwise:
            return [(n - 1 - cy, cx) for cx, cy in self.cells]
        return [(cy, n - 1 - cx) for cx, cy in self.cells]


class Bag:
    """7種を1セットずつシャッフルして出す"""

    def __init__(self):
        self.queue = []

    def _fill(self):
        if not self.queue:
            self.queue = KINDS[:]
            random.shuffle(self.queue)

    def next(self):
        self._fill()
        return self.queue.pop()

    def peek(self):
        self._fill()
        return self.queue[-1]


class Tetris:
    def __init__(self, time_limit=None, gravity_ms=None, speed_up=0, time_scale=1.0,
                 bonus_small=True):
        self.time_limit = time_limit    # None なら時間無制限 (チュートリアル用)
        self.bonus_small = bonus_small  # False ならボーナス中もふつうの形のブロック (レベル3・鬼)
        self.gravity_ms = gravity_ms    # None ならレベルに応じた速さ
        self.speed_up = speed_up        # はじめから速くする段階 (いまは使っていない)
        self.time_scale = time_scale    # 鬼レベル用: のこり時間のへる速さ
        self.reset()

    def reset(self):
        self.board = [[None] * COLS for _ in range(ROWS)]
        # ブロック1つ1つの番号 (同じ十字で何度も点が入らないように使う)
        self.ids = [[None] * COLS for _ in range(ROWS)]
        self.next_id = 0
        self.scored_crosses = set()     # もう点数を入れた十字
        self.crosses = 0                # 十字をそろえた回数
        self.events = []                # 画面に知らせること (十字がそろった など)
        self.bag = Bag()
        self.bonus_ms = 0               # ボーナスタイムののこり (0 ならボーナスなし)
        self.bonus_animals = []         # ボーナス中に出る小さいブロックの動物 (何しゅるいか)
        self.bonus_bag = []
        self.bonus_next = None          # ボーナス中のつぎのブロック (動物, 形)
        self.current = self.spawn()
        self.hold = None                # ホールド中のブロック (動物, 形)
        self.can_hold = True
        self.score = 0
        self.lines = 0
        self.level = 1
        self.game_over = False
        self.topped_out = False         # 一番上まで積み上がった (くずれるエフェクトの合図)
        self.time_up = False
        self.paused = False
        self.fall_timer = 0
        self.time_left = self.time_limit
        # 動かしているブロックが下に動いて通ったマス。
        # ハードドロップで一気に落としても、とちゅうのアイテムや爆弾にあたるようにするため
        self.trail = []
        # チュートリアルで「何をしたか」を数えるための記録
        self.stats = dict(left=0, right=0, cw=0, ccw=0, soft=0, hard=0, hold=0, locks=0)

    # --- つぎのブロック ---
    def _new_bonus_piece(self):
        """ボーナス中のブロック: 動物は数しゅるいの中から順番に、形は3つ・1つの小さい形"""
        if not self.bonus_bag:
            self.bonus_bag = self.bonus_animals[:]
            random.shuffle(self.bonus_bag)
        shapes = list(BONUS_SHAPES)
        shape = random.choices(shapes, [BONUS_SHAPES[k] for k in shapes])[0]
        return (self.bonus_bag.pop(), shape)

    def spawn(self):
        """つぎのブロックを出す。ボーナスタイム中は十字を作りやすい小さいブロック"""
        if self.bonus_ms > 0 and self.bonus_next:
            kind, shape = self.bonus_next
            self.bonus_next = self._new_bonus_piece()
            return Piece(kind, shape)
        return Piece(self.bag.next())

    def next_preview(self):
        """NEXT に出すブロック (動物, 形)"""
        if self.bonus_ms > 0 and self.bonus_next:
            return self.bonus_next
        k = self.bag.peek()
        return (k, k)

    def start_bonus(self, ms):
        """ボーナスタイムを始める (ボーナス中ならのこり時間をもどす)"""
        if self.bonus_ms <= 0 and self.bonus_small:
            # ボーナス中に出てくる動物をえらぶ (少なめにしておくと十字が作りやすい)
            self.bonus_animals = random.sample(KINDS, BONUS_ANIMALS)
            self.bonus_bag = []
            self.bonus_next = self._new_bonus_piece()
        self.bonus_ms = ms

    @property
    def finished(self):
        return self.game_over or self.time_up

    def clear_board(self):
        """スコア・ライン・時間はそのままで盤面だけ空にする"""
        self.board = [[None] * COLS for _ in range(ROWS)]
        self.ids = [[None] * COLS for _ in range(ROWS)]
        self.current = self.spawn()
        self.can_hold = True
        self.game_over = False
        self.topped_out = False
        self.fall_timer = 0
        self.trail = []

    # --- 判定 ---
    def valid(self, blocks):
        for x, y in blocks:
            if x < 0 or x >= COLS or y >= ROWS:
                return False
            if y >= 0 and self.board[y][x] is not None:
                return False
        return True

    def fall_interval(self):
        if self.gravity_ms is not None:
            return self.gravity_ms
        return max(60, 800 - (self.level - 1 + self.speed_up) * 70)

    # --- 操作 ---
    def move(self, dx, dy):
        p = self.current
        if self.valid(p.blocks(x=p.x + dx, y=p.y + dy)):
            p.x += dx
            p.y += dy
            if dy > 0:
                self.trail.extend(p.blocks())
            return True
        return False

    def shift(self, dx):
        if self.move(dx, 0):
            self.stats["left" if dx < 0 else "right"] += 1

    def rotate(self, clockwise=True):
        p = self.current
        new_cells = p.rotated(clockwise)
        for kx, ky in KICKS:
            if self.valid(p.blocks(cells=new_cells, x=p.x + kx, y=p.y + ky)):
                p.cells = new_cells
                p.x += kx
                p.y += ky
                self.stats["cw" if clockwise else "ccw"] += 1
                return

    def soft_drop(self):
        self.stats["soft"] += 1
        if self.move(0, 1):         # ソフトドロップでは点数は増えない
            self.fall_timer = 0
        else:
            self.lock()

    def hard_drop(self):
        self.stats["hard"] += 1
        dist = 0
        while self.move(0, 1):
            dist += 1
        self.score += dist * 2
        self.lock()

    def hold_piece(self):
        if not self.can_hold:
            return
        held = (self.current.kind, self.current.shape)
        self.current = self.spawn() if self.hold is None else Piece(*self.hold)
        self.hold = held
        self.can_hold = False
        self.fall_timer = 0
        self.stats["hold"] += 1
        # 出てきたブロックが積んであるブロックと重なったら、積み上がったのと同じあつかい
        # (前はそのまま重なって、ブロックが上書きされることがあった)
        if not self.valid(self.current.blocks()):
            self.topped_out = True

    def ghost_y(self):
        p = self.current
        y = p.y
        while self.valid(p.blocks(y=y + 1)):
            y += 1
        return y

    # --- 固定・ライン消去 ---
    def lock(self):
        self.stats["locks"] += 1
        # 一番上まで積み上がってもゲームオーバーにはせず、topped_out で知らせる
        placed = []                     # いま置いたブロックの番号
        for x, y in self.current.blocks():
            if y < 0:
                self.topped_out = True
                return
            self.board[y][x] = self.current.kind
            self.ids[y][x] = self.new_id()
            placed.append(self.ids[y][x])
        self.clear_lines()
        self.check_crosses(placed)
        self.current = self.spawn()
        self.can_hold = True
        self.fall_timer = 0
        if not self.valid(self.current.blocks()):
            self.topped_out = True

    def new_id(self):
        self.next_id += 1
        return self.next_id

    def clear_lines(self):
        keep = [y for y, row in enumerate(self.board) if any(c is None for c in row)]
        cleared = ROWS - len(keep)
        if cleared:
            rows = [y for y in range(ROWS) if y not in keep]
            empty = lambda: [[None] * COLS for _ in range(cleared)]
            self.board = empty() + [self.board[y] for y in keep]
            self.ids = empty() + [self.ids[y] for y in keep]
            self.lines += cleared
            self.score += LINE_SCORES[cleared] * self.level
            bonus = MULTI_LINE_BONUS.get(cleared, 0)     # 2れつ以上いっしょに消すとボーナス
            self.score += bonus
            self.level = self.lines // 10 + 1
            self.events.append({"type": "lines", "n": cleared, "bonus": bonus, "rows": rows})

    def check_crosses(self, placed=()):
        """同じ動物が ＋ の形にそろっていたら点数を入れる。十字とみなすのは次の3つがそろったとき:
            1. まん中と上下左右の5つが同じ動物
            2. ななめの4マスには同じ動物がない
               (同じ動物のかたまりの中にかくれた ＋ は、十字に見えないので数えない)
            3. いま置いたブロック (placed) が十字の中に入っている
               (ラインが消えて下がっただけで、たまたまできた ＋ は数えない)
        ブロックは消えずに残るが、同じ5つのブロックの十字で点が入るのは1回だけ"""
        placed = set(placed)
        for y in range(1, ROWS - 1):
            for x in range(1, COLS - 1):
                kind = self.board[y][x]
                if kind is None:
                    continue
                cells = [(x, y), (x, y - 1), (x, y + 1), (x - 1, y), (x + 1, y)]
                if any(self.board[cy][cx] != kind for cx, cy in cells):
                    continue
                corners = [(x - 1, y - 1), (x + 1, y - 1), (x - 1, y + 1), (x + 1, y + 1)]
                if any(self.board[cy][cx] == kind for cx, cy in corners):
                    continue
                if not placed & {self.ids[cy][cx] for cx, cy in cells}:
                    continue
                key = frozenset(self.ids[cy][cx] for cx, cy in cells)
                if key in self.scored_crosses:
                    continue
                self.scored_crosses.add(key)
                self.crosses += 1
                self.score += CROSS_SCORE
                self.events.append({"type": "cross", "cells": cells, "kind": kind})

    # --- 毎フレーム ---
    def update(self, dt):
        if self.finished or self.paused or self.topped_out:
            return
        if self.time_left is not None:
            if self.bonus_ms > 0:           # ボーナスタイム中はのこり時間がへらない
                self.bonus_ms = max(0, self.bonus_ms - dt)
            else:
                self.time_left -= dt * self.time_scale
                if self.time_left <= 0:
                    self.time_left = 0
                    self.time_up = True
                    return
        self.fall_timer += dt
        if self.fall_timer >= self.fall_interval():
            self.fall_timer = 0
            if not self.move(0, 1):
                self.lock()


class Controls:
    """ゲーム中のキー操作 (どのキーが何をするかは KEY_ACTIONS で決めている)。
        ← → / A D   : いどう (押しっぱなしで続けて動く)
        ↓ / S       : はやく落とす (押しっぱなしで続けて落ちる)
        ↓↓ / SS     : すばやく2回押すと一気に落とす (ハードドロップ)
        ↑ / W X     : かいてん
        SPACE / C   : ホールド
    pygame のキーリピートは使わず、自分で押しっぱなしを数えている。
    そうしないと「↓の押しっぱなし」と「↓をすばやく2回」の区別がつかないため"""

    def __init__(self):
        self.held = {}          # 押しっぱなしの操作 ("left" など): つぎに動くまでの時間
        self.down_taps = []     # ↓ (S) を押した時刻 (すばやく押したかを調べる)
        self.now = 0            # ゲームの中の時計 (ミリ秒)

    def reset(self):
        self.held.clear()
        self.down_taps.clear()

    def press(self, game, key):
        if game.topped_out:
            return
        action = KEY_ACTIONS.get(key)
        if action == "down":
            self.down_taps = [t for t in self.down_taps if self.now - t <= TAP_WINDOW_MS]
            self.down_taps.append(self.now)
            if len(self.down_taps) >= HARD_DROP_TAPS:
                self.down_taps.clear()
                self.held.pop("down", None)     # 一気に落としたら押しっぱなしの続きは止める
                game.hard_drop()
                return
            game.soft_drop()
            self.held["down"] = REPEAT_DELAY_MS
        elif action in ("left", "right"):
            game.shift(-1 if action == "left" else 1)
            self.held[action] = REPEAT_DELAY_MS
            self.held.pop("right" if action == "left" else "left", None)
        elif action == "rotate":
            game.rotate(clockwise=True)
        elif action == "hold":
            game.hold_piece()

    def release(self, key):
        self.held.pop(KEY_ACTIONS.get(key), None)

    def update(self, game, dt):
        """押しっぱなしのキーをくり返す"""
        self.now += dt
        for action in list(self.held):
            t = self.held[action] - dt
            while t <= 0 and action in self.held and not game.topped_out:
                if action == "down":
                    game.soft_drop()
                else:
                    game.shift(-1 if action == "left" else 1)
                t += REPEAT_RATE_MS
            if action in self.held:
                self.held[action] = t


# ================= 落ちてくるアイテム =================
class Items:
    """上から落ちてくるもの (とくしゅアイテムや爆弾) の管理"""

    def __init__(self, first_ms=ITEM_FIRST_MS, interval=ITEM_INTERVAL_MS, choices=None,
                 weights=None, max_falling=1, speed=ITEM_SPEED, warn_ms=0, arm_y=None,
                 start_y=-CELL):
        self.falling = []
        self.pending = []           # 「！」で知らせている最中 (まだ落ちてきていない)
        self.speed = speed          # 落ちる速さ (ピクセル/秒)
        self.warn_ms = warn_ms      # 落ちてくる前に知らせる時間 (0 なら知らせない)
        # arm_y: ここより下に来るまでは、動かしているブロックにあたっても効かない
        # (None ならいつでも効く)。爆弾にいきなり当たらないようにするため
        self.arm_y = arm_y
        self.start_y = start_y      # どの高さにあらわれるか (ふつうは画面の上の外)
        self.timer = first_ms
        self.interval = interval
        # choices: チュートリアル用。このリストの中から同じ確率で出す (空なら出さない)
        self.choices = choices
        # weights: {しゅるい: 出やすさ}。指定がなければとくしゅアイテム
        self.weights = weights or {k: v["weight"] for k, v in ITEM_TYPES.items()}
        self.max_falling = max_falling      # 同時に落ちてくる数の上限
        self.blocked = set()                # いまは出さないもの (鬼レベルのボーナスのあとの虹色など)
        self.force = None                   # つぎにかならず出すもの (鬼レベルの虹色)

    def pick(self):
        if self.choices is not None:
            return random.choice(self.choices) if self.choices else None
        if self.force:
            kind, self.force = self.force, None
            return kind
        kinds = [k for k in self.weights if k not in self.blocked]
        if not kinds:
            return None
        return random.choices(kinds, [self.weights[k] for k in kinds])[0]

    def update(self, dt, game, others=()):
        """落ちてくるものを動かし、起きたこと (出てきた・あたった) のリストを返す。
        others: ほかの Items (同じ列に重ならないようにするため)"""
        events = []
        if len(self.falling) + len(self.pending) < self.max_falling:
            self.timer -= dt
            kind = self.pick() if self.timer <= 0 else None
            col = self.choose_col(game, others) if kind else None
            if kind and col is None:            # あらわれる場所がない (積み上がっている) ときは少し待つ
                self.timer = 500
            elif kind:
                self.timer = random.randint(*self.interval)
                it = {"kind": kind, "col": col, "y": float(self.start_y),
                      "armed": self.arm_y is None, "warn": self.warn_ms}
                (self.pending if self.warn_ms else self.falling).append(it)
                events.append({"type": "appear", "kind": kind})
        for it in list(self.pending):           # 「！」の時間がおわったらあらわれる
            it["warn"] -= dt
            if it["warn"] <= 0:
                self.pending.remove(it)
                self.falling.append(it)
                events.append({"type": "drop", "kind": it["kind"],
                               "x": it["col"] * CELL + CELL / 2, "y": it["y"] + CELL / 2})
        for it in list(self.falling):
            it.setdefault("armed", self.arm_y is None)     # 足りない項目があっても止まらないように
            it["y"] += self.speed * dt / 1000
            self.update_armed(it, game)
            touched = self.touch(it, game)
            if touched:
                self.falling.remove(it)
                events.append({"type": touched, "kind": it["kind"],
                               "x": it["col"] * CELL + CELL / 2, "y": it["y"] + CELL / 2})
        return events

    def choose_col(self, game, others):
        """あらわれる列をえらぶ。
        いま動かしているブロックの真上・ほかに落ちているものと同じ列はさける。
        あらわれる高さまで積み上がっている列には出さない (出たとたん積んだブロックに重なるので)"""
        row = int(self.start_y // CELL) + 1      # あらわれた場所のすぐ下の行
        if row < 0:
            free = list(range(COLS))
        else:
            free = [c for c in range(COLS)
                    if all(game.board[r][c] is None for r in range(0, min(row, ROWS - 1) + 1))]
        busy = {x for x, y in game.current.blocks()}
        for group in (self, *others):
            busy |= {it["col"] for it in group.falling + group.pending}
        cols = [c for c in free if c not in busy] or free
        return random.choice(cols) if cols else None

    def clear(self):
        self.falling.clear()
        self.pending.clear()

    @staticmethod
    def overlaps_piece(it, game):
        """動かしているブロック (とこの一瞬に通りすぎたマス) と重なっているか"""
        rect = pygame.Rect(it["col"] * CELL, int(it["y"]), CELL, CELL)
        # trail は、ハードドロップなどでこの一瞬に通りすぎたマス
        for x, y in set(game.current.blocks()) | set(game.trail):
            if pygame.Rect(x * CELL, y * CELL, CELL, CELL).colliderect(rect):
                return True
        return False

    def update_armed(self, it, game):
        """上のほうにいる間と、ブロックと重なったまま下りてきたときは効かない。
        ブロックからはなれて、十分下まで来たら効くようになる"""
        if not it["armed"] and it["y"] >= self.arm_y and not self.overlaps_piece(it, game):
            it["armed"] = True

    def touch(self, it, game):
        """動かしているブロックにあたったら "hit" (効果あり)。
        積み終わったブロックや床に落ちたら "land" (効果なしで消える)。まだなら None"""
        col, top = it["col"], it["y"]
        # 落ちているブロック (プレイヤーが動かしているブロック) だけが効果あり
        if it["armed"] and self.overlaps_piece(it, game):
            return "hit"
        # 積み終わったブロック・床: 効果なし
        bottom = top + CELL
        if bottom >= HEIGHT:
            return "land"
        row = int(bottom // CELL)
        if row >= 0 and game.board[row][col] is not None:
            return "land"
        return None


# ================= ランキング =================
RANKING_FILE = os.path.join(HERE, "ranking.json")
RANKING_KEY = "animal_block_remove_ranking"     # ブラウザ版の保存場所 (localStorage) の名前
RANK_SIZE = 10          # レベルごとに何位まで残すか
NAME_MAX = 6            # 名前の文字数


class Ranking:
    """レベルごとのランキング。ゲームと同じフォルダの ranking.json に保存する。
    ファイルが読めない・書けないときも、ゲームはそのまま遊べる (そのときは閉じると消える)"""

    def __init__(self, path=RANKING_FILE):
        self.path = path
        self.lists = {lv: [] for lv in DIFFICULTY}
        self.oni_unlocked = False
        self.save_ok = True
        self.load()

    def _read(self):
        """保存してあるデータを読む。パソコンは ranking.json、ブラウザは localStorage"""
        if WEB:
            import platform
            text = platform.window.localStorage.getItem(RANKING_KEY)
            if not text:
                raise FileNotFoundError
            return json.loads(str(text))
        with open(self.path, encoding="utf-8") as f:
            return json.load(f)

    def _write(self, data):
        if WEB:
            import platform
            # 日本語の名前が文字化けしないように、\u3042 のような形で保存する
            platform.window.localStorage.setItem(RANKING_KEY, json.dumps(data))
            return
        tmp = self.path + ".tmp"            # とちゅうで止まってもこわれないように別名で書いてから入れかえる
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=1)
        os.replace(tmp, self.path)

    def load(self):
        try:
            data = self._read()
            for lv in DIFFICULTY:
                rows = data.get("levels", {}).get(str(lv), [])
                self.lists[lv] = [{"name": str(r["name"])[:NAME_MAX], "score": int(r["score"])}
                                  for r in rows][:RANK_SIZE]
            self.oni_unlocked = bool(data.get("oni_unlocked", False))
        except FileNotFoundError:
            pass                                # はじめて遊ぶときはファイルがない
        except Exception as e:                  # こわれたデータでもゲームは止めない
            print(f"ランキングを読みこめませんでした: {e}")

    def save(self):
        data = {"levels": {str(lv): rows for lv, rows in self.lists.items()},
                "oni_unlocked": self.oni_unlocked}
        try:
            self._write(data)
            self.save_ok = True
        except Exception as e:
            self.save_ok = False
            print(f"ランキングを保存できませんでした: {e}")

    def best(self, lv):
        rows = self.lists[lv]
        return rows[0]["score"] if rows else 0

    def place(self, lv, score):
        """この点数なら何位に入るか (1〜)。入らなければ None"""
        if score <= 0:
            return None
        rows = self.lists[lv]
        for i, r in enumerate(rows):
            if score > r["score"]:
                return i + 1
        return len(rows) + 1 if len(rows) < RANK_SIZE else None

    def reset_oni(self):
        """鬼レベルを、まだえらべない状態にもどす"""
        self.oni_unlocked = False
        self.save()

    def clear_rankings(self):
        """ランキング (ハイスコア) を全部けす"""
        self.lists = {lv: [] for lv in DIFFICULTY}
        self.save()

    def reset_all(self):
        """はじめて遊ぶときと同じ状態にもどす"""
        self.lists = {lv: [] for lv in DIFFICULTY}
        self.oni_unlocked = False
        self.save()

    def add(self, lv, name, score):
        """ランキングに入れて、その順位 (1〜) を返す"""
        rank = self.place(lv, score)
        if rank is None:
            return None
        self.lists[lv].insert(rank - 1, {"name": name, "score": score})
        del self.lists[lv][RANK_SIZE:]
        return rank


# 名前入力のボタン (名前はキーボードで打つ)
NAME_BUTTONS = ["けす", "けってい"]
# 名前の欄の場所 (日本語入力の変換の候補もこの近くに出る)
NAME_BOX = pygame.Rect(WIDTH // 2 - 170, 258, 340, 60)


# ================= 効果音・BGM =================
NOTE_INDEX = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5,
              "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}


def note_freq(name):
    """"C5" のような音の名前を周波数にする (None は休み)"""
    if not name:
        return 0
    midi = 12 * (int(name[-1]) + 1) + NOTE_INDEX[name[:-1]]
    return 440 * 2 ** ((midi - 69) / 12)


class SoundBox:
    """効果音と BGM をプログラムで作って鳴らす。
    録音した音やほかの曲は使わず、波の形から作っているので著作権の心配はない。
    音が出せないパソコンでは何もしない (ゲームはそのまま遊べる)。

    ブラウザ版では Python がおそいので、音を一度に作るとページが「応答しません」になる。
    そこで step() で、画面の合間に少しずつ作る (できた音から鳴るようになる)"""

    YIELD_EVERY = 800           # この回数の計算ごとに、ひと休みできるところを作る

    def __init__(self):
        self.ok = False
        self.sounds = {}
        self.bgm = None
        self.bgm_channel = None
        self.tried_again = False
        self._job = None        # 音を作っている途中の仕事
        self.setup()

    def setup(self):
        if array is None:
            return
        try:
            init = pygame.mixer.get_init()
            if not init:
                return
            self.rate, _, self.channels = init
            # 計算は 24000Hz くらいの細かさで行い、あとで同じ値をならべて mixer の速さに合わせる
            self.repeat = max(1, self.rate // 22050)
            self.gen_rate = self.rate // self.repeat
            self.ok = True
            self._job = self._build()
            if not WEB:
                self.finish()       # パソコンでは一度に作ってしまう (一瞬で終わる)
        except Exception as e:
            self.ok = False
            print(f"音を出せません: {e}")

    def step(self, budget_ms=6):
        """音を少しだけ作る (ブラウザ版で毎回の画面の合間に呼ぶ)"""
        if not self._job:
            return
        end = time.perf_counter() + budget_ms / 1000
        try:
            while time.perf_counter() < end:
                next(self._job)
        except StopIteration:
            self._job = None
        except Exception as e:
            self._job = None
            print(f"音を作れませんでした: {e}")

    def finish(self):
        """残りの音を全部作る"""
        while self._job:
            self.step(1000)

    def retry(self):
        """ブラウザは、キーを押すまで音を出させてくれないことがある。
        はじめてキーを押したときに、もう一度音の準備をする"""
        if self.ok or self.tried_again or (WEB and not WEB_SOUND):
            return
        self.tried_again = True
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init(22050, -16, 1, 512)
        except Exception as e:
            print(f"音を出せません: {e}")
            return
        self.setup()

    # ここから下の _wave / _noise / _make / _build は「少しずつ作る」ための書き方
    # (yield のところでひと休みし、つづきはつぎの画面のときに計算する)
    def _wave(self, notes, shape, vol):
        """[(音の名前, ミリ秒), ...] から波形 (数のリスト) を作る"""
        r = self.gen_rate
        out = []
        count = 0
        for name, ms in notes:
            n = int(r * ms / 1000)
            f = note_freq(name)
            if not f:
                out.extend([0.0] * n)
                continue
            attack = max(1, int(r * 0.004))
            release = max(1, int(n * 0.3))
            step = f / r
            for i in range(n):
                ph = (step * i) % 1.0
                if shape == "square":           # ピコピコした音
                    v = 1.0 if ph < 0.25 else -0.6
                else:                           # 三角波: やわらかい音
                    v = 4 * abs(ph - 0.5) - 1
                env = min(1.0, i / attack, (n - i) / release)
                out.append(v * env * vol)
                count += 1
                if count % self.YIELD_EVERY == 0:
                    yield
        return out

    def _noise(self, ms, vol):
        """ザーッという音 (ランダムな波) をだんだん小さくする。爆発の音に使う"""
        n = int(self.gen_rate * ms / 1000)
        out, last = [], 0.0
        for i in range(n):
            last = last * 0.75 + random.uniform(-1, 1) * 0.25    # 高い音をけずって低く太い音に
            out.append(last * vol * (1 - i / n) ** 2 * 2.5)
            if i % self.YIELD_EVERY == 0:
                yield
        return out

    def _make(self, *voices):
        """いくつかの波形を重ねて pygame の Sound にする"""
        n = max(len(v) for v in voices)
        mixed = array("h", bytes(2 * n))
        for i in range(n):
            s = 0.0
            for v in voices:
                if i < len(v):
                    s += v[i]
            mixed[i] = int(max(-1.0, min(1.0, s)) * 32000)
            if i % self.YIELD_EVERY == 0:
                yield
        # mixer の速さ・ステレオに合わせて、同じ値をならべる (この部分は速い)
        rep = self.repeat * self.channels
        if rep == 1:
            data = mixed
        else:
            data = array("h", bytes(2 * n * rep))
            for j in range(rep):
                data[j::rep] = mixed
        return pygame.mixer.Sound(buffer=data.tobytes())

    def _build(self):
        sq, tri = "square", "triangle"
        w = self._wave
        make = self._make

        def sound(name, *parts):
            """parts: (notes, shape, vol) か ("noise", ms, vol)"""
            voices = []
            for part in parts:
                if part[0] == "noise":
                    voices.append((yield from self._noise(part[1], part[2])))
                else:
                    voices.append((yield from w(*part)))
            self.sounds[name] = yield from make(*voices)

        # よく鳴る音から先に作る
        yield from sound("line", ([("E5", 50), ("A5", 50), ("E6", 110)], sq, 0.16))
        yield from sound("click", ([("A6", 35)], sq, 0.10))
        yield from sound("appear", ([("E6", 50), ("B6", 90)], sq, 0.10))
        yield from sound("score", ([("C6", 60), ("E6", 60), ("G6", 60), ("C7", 180)], sq, 0.22))
        yield from sound("time", ([("G5", 50), ("C6", 50), ("E6", 50), ("G6", 50), ("C7", 50),
                                   ("E7", 200)], tri, 0.5))
        # 爆弾: 出てきたときの「ブッブー」という注意の音と、ドカーンという爆発の音
        yield from sound("bomb_appear", ([("A3", 90), (None, 40), ("A3", 90)], sq, 0.16))
        yield from sound("bomb", ("noise", 650, 0.9), ([("C3", 120), ("G2", 260)], tri, 0.5))
        # 十字がそろったとき / 2れつ以上いっしょに消したとき
        yield from sound("cross", ([("A5", 50), ("C#6", 50), ("E6", 50), ("A6", 50), ("C#7", 220)],
                                   tri, 0.5))
        yield from sound("multi", ([("C5", 60), ("G5", 60), ("C6", 60), ("E6", 60), ("G6", 60),
                                    ("C7", 300)], sq, 0.18),
                         ([("C4", 240), ("G4", 300)], tri, 0.35))
        yield from sound("rainbow", ([("C5", 80), ("E5", 80), ("G5", 80), ("C6", 80), ("E6", 80),
                                      ("G6", 80), ("C7", 420)], sq, 0.18),
                         ([("C4", 480), ("C5", 420)], tri, 0.35))
        # ばくだんストップ: シュワーッと火が消える音と、キラッとした音
        yield from sound("defuse", ("noise", 400, 0.35),
                         ([(None, 150), ("G6", 70), ("C7", 70), ("G7", 220)], tri, 0.45))
        yield from sound("bonus_end", ([("G5", 100), ("E5", 100), ("C5", 280)], sq, 0.18))
        # 「あと1分」「あと30秒」の知らせ: ピピッ
        yield from sound("call", ([("A5", 90), (None, 50), ("A5", 90), (None, 50), ("E6", 200)], sq, 0.18))
        # えらべないときの「ブッ」
        yield from sound("buzz", ([("C3", 160)], sq, 0.16))
        # メニューで ↑↓ を押したときの「コッ」
        yield from sound("move", ([("E6", 28)], tri, 0.35))
        # 一番上まで積み上がって、ブロックがくずれるときの「ガラガラッ」
        yield from sound("collapse", ("noise", 700, 0.55),
                         ([("G5", 60), ("E5", 60), ("C5", 60), ("G4", 60), ("E4", 60), ("C4", 220)], sq, 0.14),
                         ([("C3", 200), ("G2", 400)], tri, 0.4))
        # ランキング画面のファンファーレ
        yield from sound("rankin", ([("G5", 110), ("G5", 110), ("G5", 110), ("C6", 140), (None, 60),
                                     ("E6", 110), ("C6", 110), ("G6", 420)], sq, 0.16),
                         ([("C4", 330), ("E4", 310), ("G4", 640)], tri, 0.3))

        # ボーナスタイムの BGM (このゲームのために作ったオリジナルのメロディ。くり返し鳴らす)
        eighth = 150
        melody = ("C5 E5 G5 E5 A5 G5 E5 G5  F5 A5 C6 A5 G5 E5 D5 E5  "
                  "C5 E5 G5 C6 B5 G5 A5 B5  C6 G5 E5 G5 C6 - C6 -")
        bass = "C3 C3 G2 G2  F2 F2 G2 G2  C3 C3 E3 E3  F2 G2 C3 C3"
        lead = [(None if n == "-" else n, eighth) for n in melody.split()]
        low = [(n, eighth * 2) for n in bass.split()]
        lead_wave = yield from w(lead, sq, 0.12)
        low_wave = yield from w(low, tri, 0.25)
        self.bgm = yield from make(lead_wave, low_wave)

    def play(self, name):
        if self.ok and name in self.sounds:     # まだできていない音は鳴らさない
            self.sounds[name].play()

    def start_bgm(self):
        if self.ok and self.bgm and self.bgm_channel is None:
            self.bgm_channel = self.bgm.play(loops=-1)

    def stop_bgm(self):
        if self.ok and self.bgm:
            self.bgm.stop()
        self.bgm_channel = None

    def pause_bgm(self, paused):
        if self.ok and self.bgm_channel is not None:
            if paused:
                self.bgm_channel.pause()
            else:
                self.bgm_channel.unpause()


# ================= 画像の読み込み =================
_image_cache = {}
_scaled_cache = {}


def load_image(name):
    """assets フォルダの画像を読み込む。見つからなければ None (一度読んだら使い回す)"""
    if name not in _image_cache:
        path = os.path.join(ASSET_DIR, name)
        img = None
        if os.path.exists(path):
            try:
                img = pygame.image.load(path).convert_alpha()
            except pygame.error as e:
                print(f"画像を読み込めませんでした: {path} ({e})")
        _image_cache[name] = img
    return _image_cache[name]


def scaled_image(name, size):
    """画像を指定サイズに縮小したもの (なければ None)"""
    key = (name, size)
    if key not in _scaled_cache:
        img = load_image(name)
        _scaled_cache[key] = pygame.transform.smoothscale(img, size) if img else None
    return _scaled_cache[key]


def fit_image(name, max_w, max_h):
    """縦横比を保ったまま枠に収まるように縮小 (なければ None)"""
    img = load_image(name)
    if img is None:
        return None
    w, h = img.get_size()
    scale = min(max_w / w, max_h / h)
    return scaled_image(name, (max(1, int(w * scale)), max(1, int(h * scale))))


# ================= 描画の部品 =================
_tile_cache = {}


def animal_tile(kind, size):
    """動物のブロック。画像があれば画像、なければドット絵 (一度作ったら使い回す)"""
    key = (kind, size)
    if key not in _tile_cache:
        base = COLORS[kind]
        surf = pygame.Surface((size, size))
        surf.fill(tuple(int(c * 0.7) for c in base))
        img = scaled_image(IMAGE_FILES[kind], (size, size))
        if img:
            surf.blit(img, (0, 0))
        else:
            draw_pixel_art(surf, ANIMALS[kind], {**PALETTE, "B": base}, 0, 0, size / 10)
        pygame.draw.rect(surf, tuple(int(c * 0.45) for c in base), surf.get_rect(), 1)
        _tile_cache[key] = surf
    return _tile_cache[key]


def draw_pixel_art(surf, art, palette, ox, oy, px):
    for r, row in enumerate(art):
        for c, ch in enumerate(row):
            if ch == ".":
                continue
            x0, y0 = round(ox + c * px), round(oy + r * px)
            x1, y1 = round(ox + (c + 1) * px), round(oy + (r + 1) * px)
            surf.fill(palette[ch], (x0, y0, x1 - x0, y1 - y0))


def draw_big_cat(surf, cx, top, px):
    """大きな猫を描く。title_cat.png があればそれを、なければドット絵を使う"""
    w, h = 16 * px, 14 * px
    img = fit_image(TITLE_CAT_FILE, w, h)
    if img:
        surf.blit(img, img.get_rect(midtop=(cx, top)))
    else:
        draw_pixel_art(surf, BIG_CAT, {**PALETTE, "B": (250, 190, 120)}, cx - 8 * px, top, px)


def rainbow_color(t_ms, offset=0, sat=85, val=100):
    """時間とともに色が変わる虹色"""
    c = pygame.Color(0, 0, 0)
    c.hsva = ((t_ms * 0.3 + offset) % 360, sat, val, 100)
    return (c.r, c.g, c.b)


def draw_item(surf, kind, cx, top, px, t_ms=0):
    """アイテムのキャラクターを描く (cx は横のまん中、top は上の端)"""
    left = cx - len(ITEM_ART[0]) * px / 2
    if kind == "rainbow":       # ボーナスタイムはロボットのキャラクター
        draw_bonus_chara(surf, cx, top, px)
    else:
        draw_pixel_art(surf, ITEM_ART, {**PALETTE, "B": ITEM_TYPES[kind]["color"]}, left, top, px)


def draw_bonus_chara(surf, cx, top, px):
    """ボーナスタイムのロボットを、ほかのアイテムと同じ大きさ (12ドット分の四角) に描く。
    assets/bonus_chara.png があれば画像、なければドット絵"""
    size = len(ITEM_ART) * px
    # 画像は手足が横に広くて小さいと見づらいので、ほかのアイテムより少し大きめにする
    img = fit_image(BONUS_CHARA_FILE, int(size * 1.4), int(size * 1.4))
    if img:
        # 上の端をそろえる (頭の上の「ボーナス」の文字に目がかくれないように)
        surf.blit(img, img.get_rect(midtop=(int(cx), int(top))))
    else:
        draw_pixel_art(surf, ROBOT_ART, ROBOT_PALETTE, cx - len(ROBOT_ART[0]) * px / 2, top, px)


def draw_bomb(surf, cx, top, px, t_ms=0, armed=True):
    """爆弾を描く。armed (あたると効く) のときは火花がチカチカして、まわりが赤く光る。
    まだ効かないときは火がついていない"""
    w = len(BOMB_ART[0]) * px
    if armed:
        # 後ろの赤い光 (ドキドキするように大きさと濃さが変わる)
        pulse = (math.sin(t_ms / 120) + 1) / 2
        r = int(w * (0.42 + 0.08 * pulse))
        glow = pygame.Surface((r * 2, r * 2), pygame.SRCALPHA)
        pygame.draw.circle(glow, (255, 60, 40, int(60 + 70 * pulse)), (r, r), r)
        surf.blit(glow, (int(cx - r), int(top + w * 0.62 - r)))
        spark = (255, 230, 80) if (t_ms // 80) % 2 == 0 else (255, 120, 30)
    else:
        spark = (90, 90, 100)       # 火がついていない
    pal = {"k": (55, 55, 70), "w": (190, 190, 210), "g": (130, 130, 140),
           "f": (180, 130, 70), "s": spark}
    draw_pixel_art(surf, BOMB_ART, pal, cx - w / 2, top, px)


def fmt_time(ms):
    s = max(0, (int(ms) + 999) // 1000)
    return f"{s // 60}:{s % 60:02d}"


def fmt_limit(ms):
    """制限時間を「1分」「1分30秒」のような文字にする"""
    s = ms // 1000
    m, s = divmod(s, 60)
    if m and s:
        return f"{m}分{s}秒"
    return f"{m}分" if m else f"{s}秒"


def wrap_text(font, text, width):
    """日本語向け: 1文字ずつ詰めて折り返す (、。！ などは行の先頭に来ないようにする)"""
    no_head = "、。，．！？）」』ー〜…・"
    lines = []
    for para in text.split("\n"):
        line = ""
        for ch in para:
            if line and font.size(line + ch)[0] > width and ch not in no_head:
                lines.append(line)
                line = ch
            else:
                line += ch
        lines.append(line)
    return lines


# ================= チュートリアルの内容 =================
TUTORIAL_STEPS = [
    {
        "title": "いどう",
        "text": "← → キーでブロックを左右に動かせるよ。A・D キーでもOK。\n\n左と右、両方に動かしてみよう！",
        "check": lambda d: d["left"] >= 1 and d["right"] >= 1,
    },
    {
        "title": "かいてん",
        "text": "↑ キーでブロックが回るよ。W・X キーでもOK。\n\n↑ を2回押してみよう！",
        "check": lambda d: d["cw"] >= 2,
    },
    {
        "title": "はやく落とす",
        "text": "↓ キーを押しっぱなしにすると、ブロックがはやく落ちるよ。S キーでもOK。\n\n"
                "↓ を押しっぱなしにしてみよう！",
        "check": lambda d: d["soft"] >= 6,
    },
    {
        "title": "一気に落とす",
        "text": f"↓ キーをすばやく{HARD_DROP_TAPS}回押すと、一気に下まで落ちるよ。"
                f"S キー{HARD_DROP_TAPS}回でもOK。\n"
                "点線の枠が落ちる場所の目印。\n\nやってみよう！",
        "check": lambda d: d["hard"] >= 1,
    },
    {
        "title": "ホールド",
        "text": "SPACE キーで今のブロックを右の HOLD にとっておけるよ。C キーでもOK。\n"
                "もう一度押すと入れかえられるよ。\n\nSPACE を押してみよう！",
        "check": lambda d: d["hold"] >= 1,
    },
    {
        "title": "一時停止",
        "text": "P キーを押すと、ゲームを止められるよ。もう一度 P を押すと、つづきから遊べるよ。\n\n"
                "P を2回押してみよう！",
        "check": lambda d: d["pauses"] >= 2,
        "pause_ok": True,
    },
    {
        "title": "ラインを消そう",
        "text": "横一列をうめると消えて点数になるよ。2列いじょういっしょに消すとボーナス！\n\n"
                "うさぎブロックを ↓↓ で落とそう！",
        "check": lambda d: d["lines"] >= 1,
        "setup": "line",
        "retry": True,      # 置いてもできなかったら盤面を作り直す
    },
    {
        "title": "十字そろい",
        "text": f"同じ動物が ＋ の形（まん中と上下左右）にそろうと {CROSS_SCORE}点！"
                "ななめにも同じ動物があると十字にならないよ。\n\n"
                "ねこブロックを ↓↓ で落として、十字を作ろう！",
        "check": lambda d: d["crosses"] >= 1,
        "setup": "cross",
        "retry": True,
    },
    {
        "title": "とくしゅアイテム",
        "text": f"動かしているブロックで、落ちてくるキャラを{len(ITEM_TYPES)}しゅるい全部キャッチしよう！"
                "積んだブロックや床ではダメ。",
        "check": lambda d: d["items_got"] >= len(ITEM_TYPES),
        "setup": "items",
    },
    {
        "title": "ばくだん",
        "text": f"レベル2からは、ばくだんが落ちてくるよ。動かしているブロックにあたると -{BOMB_PENALTY}点！\n"
                "「！」が出たところにあらわれるよ。\n\nよけて、3つ床に落とそう！",
        "check": lambda d: d["dodges"] >= 3,
        "setup": "bombs",
    },
    {
        "title": "ゲームオーバーなし",
        "text": "一番上まで積み上がっても、ゲームオーバーにならないよ！"
                "ブロックが全部くずれて、点数はそのまま。\n\n"
                "↓↓ でどんどん落として、一番上まで積んでみよう！",
        "check": lambda d: d["collapses"] >= 1,
        "setup": "stack",
    },
    {
        "title": "本番のルール",
        "text": f"本番の制限時間は {fmt_limit(TIME_LIMIT_MS)}！"
                "たくさんラインを消して高得点をめざそう。\n\n"
                f"レベル3で {ONI_UNLOCK_SCORE}点とると、鬼レベルに挑戦できるよ！\n"
                "ランキングに名前をのこそう！",
        "check": None,  # 最後のページ
    },
]


# ================= ブラウザ版の名前入力 =================
class WebNameInput:
    """ブラウザ版 (pygbag) の名前入力。
    ゲームの画面 (canvas) の名前の欄の上に、ブラウザの入力らんを重ねて置く。
    こうすると、ふだん使っている日本語入力 (ひらがな・カタカナ・漢字変換) がそのまま使える"""

    JS = """
(function () {
  if (window.abrName) return;
  var el = document.createElement('input');
  el.type = 'text';
  el.autocomplete = 'off';
  el.spellcheck = false;
  el.maxLength = %d;
  el.setAttribute('enterkeyhint', 'done');
  el.style.cssText = 'position:fixed;display:none;z-index:50;box-sizing:border-box;margin:0;padding:0 8px;' +
    'border:none;outline:none;background:transparent;color:#ebebeb;text-align:center;font-weight:bold;' +
    'font-family:"Hiragino Sans","Hiragino Kaku Gothic ProN","Yu Gothic","Meiryo","Noto Sans JP",sans-serif;' +
    'caret-color:#ffd25a;';
  var st = {el: el, enter: 0, esc: 0, composing: false, rect: null};
  el.addEventListener('compositionstart', function () { st.composing = true; });
  el.addEventListener('compositionend', function () { st.composing = false; });
  ['keydown', 'keyup', 'keypress'].forEach(function (type) {
    el.addEventListener(type, function (e) {
      e.stopPropagation();      // ゲームのほうにはキーをわたさない (文字がこの入力らんに入るように)
      if (type === 'keydown' && !e.isComposing && e.keyCode !== 229) {
        if (e.key === 'Enter') { st.enter++; e.preventDefault(); }
        else if (e.key === 'Escape') { st.esc++; e.preventDefault(); }
      }
    });
  });
  st.place = function () {
    var c = document.getElementById('canvas');
    if (!st.rect || !c) return;
    var b = c.getBoundingClientRect(), r = st.rect;
    var sx = b.width / r[4], sy = b.height / r[5];
    el.style.left = (b.left + r[0] * sx) + 'px';
    el.style.top = (b.top + r[1] * sy) + 'px';
    el.style.width = (r[2] * sx) + 'px';
    el.style.height = (r[3] * sy) + 'px';
    el.style.fontSize = Math.max(12, Math.round(28 * sy)) + 'px';
  };
  st.show = function (x, y, w, h, W, H) {
    st.rect = [x, y, w, h, W, H];
    st.place();
    el.style.display = 'block';
    if (document.activeElement !== el) el.focus({preventScroll: true});
  };
  st.hide = function () {
    st.rect = null;
    el.value = '';
    st.enter = 0; st.esc = 0; st.composing = false;
    el.style.display = 'none';
    el.blur();
    var c = document.getElementById('canvas');
    if (c) c.focus();
  };
  window.addEventListener('resize', st.place);
  document.body.appendChild(el);
  window.abrName = st;
})();
"""

    def __init__(self):
        import platform
        platform.window.eval(self.JS % NAME_MAX)
        self.st = platform.window.abrName

    def show(self, rect):
        self.st.show(rect.x, rect.y, rect.w, rect.h, WIDTH, HEIGHT)

    def hide(self):
        self.st.hide()

    def value(self):
        return str(self.st.el.value)

    def set_value(self, s):
        # 日本語をそのままわたすと文字化けすることがあるので、\u3042 のような形 (JSON) にしてわたす
        import platform
        platform.window.eval("window.abrName.el.value = " + json.dumps(s) + ";")

    def composing(self):
        return bool(self.st.composing)

    def take_key(self, name):
        """Enter / Esc が押されていたら True (1回だけ)"""
        n = int(getattr(self.st, name))
        if n:
            setattr(self.st, name, 0)
        return n > 0


# ================= アプリ本体 (画面の切り替え) =================
class App:
    def __init__(self):
        # 日本語入力 (IME) の変換ウィンドウが出ないようにする (pygame.init より前に)
        # 名前入力のときだけ日本語入力を使う。そのとき変換の候補が見えるようにしておく
        os.environ.setdefault("SDL_IME_SHOW_UI", "1")
        if WEB:
            # ブラウザ版: pygame.init() は音の装置まで準備しようとして、ページが止まることがある。
            # 画面と文字だけ準備して始め、音ははじめてキーを押したときに準備する (SoundBox.retry)
            pygame.display.init()
            pygame.font.init()
        else:
            pygame.mixer.pre_init(22050, -16, 1, 512)   # 効果音用 (pygame.init より前に)
            pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Animal Block Remove")
        self.stop_ime()
        self.clock = pygame.time.Clock()
        pygame.key.set_repeat(0)    # キーのくり返しは Controls で自分で数える
        self.controls = Controls()

        font_path = find_jp_font()
        self.f_small = make_font(font_path, 16)
        self.f = make_font(font_path, 20)
        self.f_mid = make_font(font_path, 28)
        self.f_big = make_font(font_path, 40)
        self.f_huge = make_font(font_path, 110)

        self.ranking = Ranking()    # ランキング (ハイスコアもここから)
        self.bombs_dodged = 0   # 爆弾をよけた数 (チュートリアルの確認用)
        self.bomb_stop_ms = 0   # ばくだんストップののこり時間
        self.level_msg_ms = 0   # 鬼レベルがまだえらべないときのお知らせ
        self.difficulty = 1     # えらんでいるレベル (1〜3)
        self.level_index = 0    # レベルえらび画面のカーソル
        self.bombs = None       # 落ちてくる爆弾 (レベル2・3のときだけ)
        self.bomb_hits = 0      # 爆弾にあたった回数
        self.booms = []         # 爆発のエフェクト
        self.game = None
        self.rain = []          # タイトル画面で降ってくる動物
        self.rain_timer = 0
        self.collapse = None    # くずれるエフェクト中のブロック (None なら再生していない)
        self.collapse_ms = 0
        self.effects = []       # 十字がそろったときの光と「+1000」
        self.sound = SoundBox()
        self.items = None       # 落ちてくるアイテム (本番のときだけ)
        self.popups = []        # 「+500点」などの浮かび上がる文字
        self.sparks = []        # キラキラ・はじける粒
        self.sparkle_timer = 0
        self.bgm_delay = 0      # ファンファーレのあと BGM を始めるまでの時間
        self.collapses = 0      # くずれた回数 (チュートリアルの確認用)
        self.bonus_cool_ms = 0  # 鬼レベル: つぎのボーナス (虹色) が落ちてくるようになるまでの時間
        self.rainbow_at = None
        self.rainbow_sent = False
        self.hits = []          # マウスでクリックできる場所 (毎回、描くときに登録しなおす)
        self.mouse_pos = None   # マウスの場所 (まだ動かしていなければ None)
        self.hand = False       # マウスの形が「指」になっているか
        self.web_name = None    # ブラウザ版の名前入力らん (パソコン版では使わない)
        self.go_title()

    # ---------- メインループ ----------
    async def run(self):
        """メインループ。ブラウザ版 (pygbag) では、毎回 await asyncio.sleep(0) で
        ブラウザに順番をゆずらないと画面が止まってしまう"""
        while True:
            # ウィンドウをドラッグしている間などは画面が止まり、そのあと dt が何秒分にもなる。
            # そのままだと時間が一気にへったり、爆弾やアイテムがワープしたりするので上限をつける
            dt = min(self.clock.tick(FPS), 100)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.quit()
                if event.type == getattr(pygame, "WINDOWFOCUSGAINED", -1):
                    # ウィンドウにもどったときも、名前入力のとき以外は文字入力を止める
                    if self.state == "name":
                        self.start_ime()
                    else:
                        self.stop_ime()
                if self.state == "name":
                    if event.type == pygame.TEXTINPUT:
                        self.text_name(event.text)
                    elif event.type == pygame.TEXTEDITING:
                        self.ime_text = event.text
                if event.type == pygame.KEYDOWN:
                    self.sound.retry()
                    getattr(self, "key_" + self.state)(event.key)
                if event.type == pygame.KEYUP:
                    self.controls.release(event.key)
                if event.type == pygame.MOUSEMOTION:
                    self.mouse_move(event.pos)
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    self.sound.retry()      # ブラウザはクリックのあとから音を出させてくれる
                    self.mouse_click(event.pos)
            getattr(self, "update_" + self.state)(dt)
            self.hits = []          # クリックできる場所は、描くときに登録しなおす
            getattr(self, "draw_" + self.state)()
            self.update_cursor()
            pygame.display.flip()
            self.sound.step()           # ブラウザ版: 音を少しずつ作る
            await asyncio.sleep(0)

    def quit(self):
        pygame.quit()
        sys.exit()

    @property
    def best(self):
        """レベルごとのハイスコア (ランキングの1位)"""
        return {lv: self.ranking.best(lv) for lv in DIFFICULTY}

    def available_levels(self):
        """いまえらべるレベル (鬼はかいほうされてから)"""
        return [lv for lv, d in DIFFICULTY.items()
                if not d.get("locked") or self.ranking.oni_unlocked]

    def start_ime(self):
        """名前入力のときだけ、キーボードの文字入力 (日本語入力も) を使えるようにする"""
        if WEB and self.web_name:   # ブラウザ版はブラウザの入力らん (WebNameInput) を使う
            self.ime_on = True
            return
        try:
            pygame.key.start_text_input()
            pygame.key.set_text_input_rect(NAME_BOX)     # 変換の候補を名前の欄の近くに出す
            self.ime_on = True
        except (pygame.error, AttributeError):
            self.ime_on = False

    @staticmethod
    def stop_ime():
        """文字入力モードを止める。
        これをしないと、日本語入力がオンのときにキーを押すと
        「p」「ぱ」などの変換ウィンドウが画面に出てしまう"""
        try:
            pygame.key.stop_text_input()
        except pygame.error:
            pass

    # ---------- マウス ----------
    def hit(self, rect, action, hover=None):
        """クリックできる場所を登録する。
        action: クリックしたときにすること  hover: マウスがのったときにすること"""
        self.hits.append((pygame.Rect(rect), action, hover))

    def hit_at(self, pos):
        """pos にあるクリックできる場所 (あとから描いたもの = 上にあるものを優先)"""
        for rect, action, hover in reversed(self.hits):
            if rect.collidepoint(pos):
                return action, hover
        return None

    def mouse_move(self, pos):
        self.mouse_pos = pos
        found = self.hit_at(pos)
        if found and found[1]:
            found[1]()          # メニューならカーソルをそこに合わせる

    def mouse_click(self, pos):
        self.mouse_pos = pos
        found = self.hit_at(pos)
        if found:
            self.hits = []      # 画面が切りかわるので、同じ瞬間の2回目のクリックは無視する
            if found[1]:
                found[1]()
            found[0]()

    def mouse_over(self, rect):
        return self.mouse_pos is not None and pygame.Rect(rect).collidepoint(self.mouse_pos)

    def update_cursor(self):
        """クリックできる場所の上では、マウスの形を「指」にする"""
        on = self.mouse_pos is not None and self.hit_at(self.mouse_pos) is not None
        if on == self.hand:
            return
        self.hand = on
        try:
            pygame.mouse.set_system_cursor(pygame.SYSTEM_CURSOR_HAND if on else pygame.SYSTEM_CURSOR_ARROW)
        except (pygame.error, AttributeError):
            pass

    def menu_item(self, rect, attr, i, key_func):
        """メニューの1行をマウスでもえらべるようにする。
        マウスがのる → カーソル (attr) が i になる。クリック → ENTER を押したのと同じ"""
        def hover():
            setattr(self, attr, i)

        def click():
            setattr(self, attr, i)
            key_func(pygame.K_RETURN)
        self.hit(rect, click, hover)

    def button(self, label, rect, action, color=GOOD, font=None):
        """クリックできるボタン (キーでも押せるボタンは、ラベルにキーの名前を書いておく)"""
        rect = pygame.Rect(rect)
        over = self.mouse_over(rect)
        pygame.draw.rect(self.screen, (58, 58, 82) if over else (36, 36, 54), rect, border_radius=10)
        pygame.draw.rect(self.screen, ACCENT if over else color, rect, 3 if over else 2, border_radius=10)
        self.text(font or self.f, label, color, rect.center, center=True)
        self.hit(rect, action)
        return rect

    def link(self, font, s, color, pos, action, center=False):
        """クリックできる文字 (マウスがのると下線が出る)"""
        r = self.text(font, s, color, pos, center=center)
        area = r.inflate(16, 8)
        if self.mouse_over(area):
            pygame.draw.line(self.screen, color, (r.left, r.bottom), (r.right, r.bottom), 2)
        self.hit(area, action)
        return r

    def back_button(self, action):
        """左上の「もどる」ボタン"""
        self.button("◀ もどる", (6, 6, 86, 30), action, color=SUB, font=self.f_small)

    def can_show(self, ch):
        """この文字をゲームの文字 (フォント) で表示できるか。絵文字などは名前に入れない"""
        try:
            return self.f_mid.metrics(ch)[0] is not None
        except (pygame.error, IndexError, TypeError):
            return True

    # ---------- 共通の描画 ----------
    def text(self, font, s, color, pos, center=False, shadow=False):
        if shadow:
            img = font.render(s, True, (0, 0, 0))
            r = img.get_rect(center=pos) if center else img.get_rect(topleft=pos)
            self.screen.blit(img, r.move(3, 3))
        img = font.render(s, True, color)
        r = img.get_rect(center=pos) if center else img.get_rect(topleft=pos)
        self.screen.blit(img, r)
        return r

    def dim(self, alpha=160, rect=None):
        rect = rect or pygame.Rect(0, 0, WIDTH, HEIGHT)
        overlay = pygame.Surface(rect.size, pygame.SRCALPHA)
        overlay.fill((0, 0, 0, alpha))
        self.screen.blit(overlay, rect.topleft)

    def box(self, rect, border=ACCENT):
        pygame.draw.rect(self.screen, (30, 30, 48), rect, border_radius=12)
        pygame.draw.rect(self.screen, border, rect, 3, border_radius=12)

    def text_with_enter(self, font, before, after, color, center):
        """「before ↩ after」を中央そろえで描く。
        ↩ は環境によってフォントに無いことがあるので、線で描いている"""
        a = font.render(before, True, color)
        b = font.render(after, True, color)
        h = font.get_height()
        iw, ih = int(h * 0.75), int(h * 0.55)   # ↩ マークの大きさ
        gap = 4
        total = a.get_width() + gap + iw + b.get_width()
        x = center[0] - total // 2
        top = center[1] - h // 2
        self.screen.blit(a, (x, top))
        x += a.get_width() + gap
        cy = center[1] + 1
        right, left = x + iw - 1, x + 1
        pygame.draw.line(self.screen, color, (right, cy - ih // 2), (right, cy), 2)   # たて線
        pygame.draw.line(self.screen, color, (right, cy), (left, cy), 2)              # よこ線
        head = max(3, ih // 2)
        pygame.draw.polygon(self.screen, color,                                       # 矢じり
                            [(left - 1, cy), (left + head, cy - head), (left + head, cy + head)])
        self.screen.blit(b, (x + iw, top))

    def draw_silhouette(self, game):
        """盤面の後ろに、オリジナルキャラクターのシルエットを大きく描く (ゆっくり上下にゆれる)"""
        t = pygame.time.get_ticks()
        if game.bonus_ms > 0:
            color = rainbow_color(t, 0, 60, 32)     # ボーナス中はうっすら虹色
        else:
            color = (32, 32, 50)
        px = 18
        w, h = len(ITEM_ART[0]) * px, len(ITEM_ART) * px
        left = (BOARD_W - w) / 2
        top = (HEIGHT - h) / 2 + math.sin(t / 600) * 6
        draw_pixel_art(self.screen, ITEM_ART, {ch: color for ch in "Bkwpnoms"}, left, top, px)

    def draw_board(self, game, show_piece=True):
        self.screen.fill(BG)
        self.draw_silhouette(game)
        for x in range(COLS + 1):
            pygame.draw.line(self.screen, GRID, (x * CELL, 0), (x * CELL, HEIGHT))
        for y in range(ROWS + 1):
            pygame.draw.line(self.screen, GRID, (0, y * CELL), (BOARD_W, y * CELL))
        for y, row in enumerate(game.board):
            for x, kind in enumerate(row):
                if kind:
                    self.screen.blit(animal_tile(kind, CELL), (x * CELL, y * CELL))
        if show_piece and not game.finished:
            p = game.current
            for x, y in p.blocks(y=game.ghost_y()):  # ゴースト
                if y >= 0:
                    rect = pygame.Rect(x * CELL, y * CELL, CELL, CELL).inflate(-4, -4)
                    pygame.draw.rect(self.screen, COLORS[p.kind], rect, 2)
            for x, y in p.blocks():
                if y >= 0:
                    self.screen.blit(animal_tile(p.kind, CELL), (x * CELL, y * CELL))
        pygame.draw.rect(self.screen, PANEL, (BOARD_W, 0, SIDE, HEIGHT))

    # ---------- 積み上がったときの「くずれる」エフェクト ----------
    COLLAPSE_MAX_MS = 2200      # エフェクトの最長時間

    def start_collapse(self):
        """盤面のブロックをバラバラに飛ばすエフェクトを始め、盤面を空にする (点数はそのまま)"""
        g = self.game
        parts = []
        for y, row in enumerate(g.board):
            for x, kind in enumerate(row):
                if kind:
                    parts.append({
                        "kind": kind,
                        "x": float(x * CELL), "y": float(y * CELL),
                        "vx": random.uniform(-170, 170),       # 横方向の速さ
                        "vy": random.uniform(-420, -120),      # 上にはねる速さ
                        "angle": 0.0,
                        "spin": random.uniform(-540, 540),     # 回転の速さ (度/秒)
                        "delay": y * 22 + random.uniform(0, 120),  # 上の段から順にくずれる
                    })
        g.clear_board()
        self.sound.play("collapse")     # ガラガラッ
        self.collapse = parts
        self.collapse_ms = 0
        self.collapses += 1
        self.effects = []
        for group in (self.items, self.bombs):
            if group:
                group.clear()               # 落ちていたアイテムや爆弾も消える

    def update_collapse(self, dt):
        """エフェクト再生中なら進めて True を返す (その間ゲームは止まる)"""
        if self.collapse is None:
            return False
        self.collapse_ms += dt
        s = dt / 1000
        for p in self.collapse:
            if self.collapse_ms < p["delay"]:
                continue
            p["vy"] += 1500 * s             # 重力
            p["x"] += p["vx"] * s
            p["y"] += p["vy"] * s
            p["angle"] += p["spin"] * s
        all_gone = all(p["y"] > HEIGHT for p in self.collapse)
        if (self.collapse_ms > 500 and all_gone) or self.collapse_ms > self.COLLAPSE_MAX_MS:
            self.collapse = None
        return True

    def draw_collapse(self):
        if self.collapse is None:
            return
        ms = self.collapse_ms
        board = pygame.Rect(0, 0, BOARD_W, HEIGHT)
        self.screen.set_clip(board)     # 右のパネルにははみ出さない
        # 最初の一瞬だけ画面がゆれる
        shake = random.randint(-4, 4) if ms < 350 else 0
        for p in self.collapse:
            tile = animal_tile(p["kind"], CELL)
            if ms >= p["delay"] and p["angle"]:
                tile = pygame.transform.rotate(tile, p["angle"])
            cx = p["x"] + CELL / 2 + shake
            cy = p["y"] + CELL / 2
            self.screen.blit(tile, tile.get_rect(center=(int(cx), int(cy))))
        # 始まった瞬間に白く光る
        if ms < 250:
            flash = pygame.Surface(board.size, pygame.SRCALPHA)
            flash.fill((255, 255, 255, int(150 * (1 - ms / 250))))
            self.screen.blit(flash, (0, 0))
        self.screen.set_clip(None)
        self.dim(150, pygame.Rect(0, HEIGHT // 2 - 55, BOARD_W, 110))   # 文字を読みやすくする帯
        self.text(self.f_big, "くずれた！", WARN, (BOARD_W // 2, HEIGHT // 2 - 20),
                  center=True, shadow=True)
        self.text(self.f, "スコアはそのまま！", TEXT, (BOARD_W // 2, HEIGHT // 2 + 28),
                  center=True, shadow=True)

    # ---------- 十字がそろったときのエフェクト ----------
    CROSS_EFFECT_MS = 1200

    def update_effects(self, dt):
        """ゲームから届いた知らせをエフェクトにして、時間を進める"""
        for ev in self.game.events:
            if ev["type"] == "cross":
                self.effects.append({"cells": ev["cells"], "kind": ev["kind"], "ms": 0})
                self.sound.play("cross")
            elif ev["type"] == "lines":
                self.line_flashes.append({"rows": ev["rows"], "ms": 0})
                y = sum(ev["rows"]) / len(ev["rows"]) * CELL + CELL / 2
                if ev["bonus"]:     # 2れつ以上: ボーナスの文字とファンファーレ
                    self.sound.play("multi")
                    self.add_popup(f"{ev['n']}れつ消し！ +{ev['bonus']}", ACCENT, BOARD_W / 2, y)
                    self.burst(BOARD_W / 2, y, None, 10 + ev["n"] * 6)
                else:
                    self.sound.play("line")
        self.game.events.clear()
        for e in self.effects:
            e["ms"] += dt
        self.effects = [e for e in self.effects if e["ms"] < self.CROSS_EFFECT_MS]
        for f in self.line_flashes:
            f["ms"] += dt
        self.line_flashes = [f for f in self.line_flashes if f["ms"] < self.LINE_FLASH_MS]

    LINE_FLASH_MS = 300

    def draw_effects(self):
        # 消えた列が白く光る
        for f in self.line_flashes:
            band = pygame.Surface((BOARD_W, CELL), pygame.SRCALPHA)
            band.fill((255, 255, 255, int(200 * (1 - f["ms"] / self.LINE_FLASH_MS))))
            for row in f["rows"]:
                self.screen.blit(band, (0, row * CELL))
        for e in self.effects:
            ms = e["ms"]
            t = ms / self.CROSS_EFFECT_MS
            # 5つのブロックがチカチカ光る
            if (ms // 100) % 2 == 0 and t < 0.7:
                glow = pygame.Surface((CELL, CELL), pygame.SRCALPHA)
                glow.fill((255, 255, 255, 140))
                for x, y in e["cells"]:
                    self.screen.blit(glow, (x * CELL, y * CELL))
            for x, y in e["cells"]:
                pygame.draw.rect(self.screen, ACCENT, (x * CELL, y * CELL, CELL, CELL), 3)
            # まん中から「+1000」が浮かび上がる
            cx, cy = e["cells"][0]
            px = min(max(cx * CELL + CELL // 2, 90), BOARD_W - 90)
            py = cy * CELL - 85 - int(40 * t)       # 十字の上に出す
            if py < 70:                             # 上のほうなら十字の下に出す
                py = cy * CELL + 2 * CELL + 50 + int(40 * t)
            self.text(self.f_mid, "十字そろい！", ACCENT, (px, py - 30), center=True, shadow=True)
            self.text(self.f_big, f"+{CROSS_SCORE}", GOOD, (px, py + 4), center=True, shadow=True)

    # ---------- とくしゅアイテム・ボーナスタイムのエフェクト ----------
    POPUP_MS = 1300

    def reset_play_effects(self):
        self.sound.stop_bgm()
        self.popups = []
        self.sparks = []
        self.booms = []
        self.line_flashes = []
        self.sparkle_timer = 0
        self.bgm_delay = 0
        self.bomb_stop_ms = 0
        self.controls.reset()

    def add_popup(self, text, color, x, y):
        """浮かび上がる文字 (color が None なら虹色)"""
        self.popups.append({"text": text, "color": color, "x": x, "y": y, "ms": 0})

    def burst(self, x, y, color, n=16):
        """はじける粒 (color が None なら虹色)"""
        for _ in range(n):
            ang = random.uniform(0, 2 * math.pi)
            sp = random.uniform(60, 240)
            self.sparks.append({"x": x, "y": y, "vx": math.cos(ang) * sp,
                                "vy": math.sin(ang) * sp - 60, "ms": 0,
                                "life": random.uniform(500, 900), "color": color,
                                "size": random.randint(3, 6), "twinkle": False})

    def apply_item(self, kind, x, y, demo=False):
        """アイテムがブロックにあたったときの効果。
        demo=True (チュートリアル) のときは、音と見た目だけで中身は変えない"""
        g = self.game
        info = ITEM_TYPES[kind]
        if kind == "gray":
            if not demo:
                g.score += ITEM_SCORE
            text, sound = f"+{ITEM_SCORE}点", "score"
        elif kind == "rainbow":
            if not demo:
                # ボーナス中にもう一度取ったら長さがもとにもどる (鬼レベルは30秒)
                g.start_bonus(DIFFICULTY[self.difficulty].get("bonus_ms", BONUS_MS))
                self.bgm_delay = 900        # ファンファーレのあとに BGM
                self.clear_bombs(None)      # ボーナス中は爆弾なし (落ちていた爆弾は虹色に消える)
            text, sound = "ボーナスタイム！", "rainbow"
        elif kind == "green":
            if not demo:
                self.stop_bombs()
            text, sound = "ばくだんストップ！", "defuse"
        else:
            if not demo:
                g.time_left += info["sec"] * 1000
            text, sound = f"時間 +{info['sec']}秒", "time"
        self.sound.play(sound)
        self.add_popup(text, info["color"], x, y)
        self.burst(x, y, info["color"], 28 if kind == "rainbow" else 16)

    def penalty(self):
        return DIFFICULTY[self.difficulty].get("penalty", BOMB_PENALTY)

    def clear_bombs(self, color=(80, 215, 130)):
        """落ちている爆弾と「！」で知らせている爆弾を、キラッと消す"""
        if self.bombs:
            for b in self.bombs.falling:
                self.burst(b["col"] * CELL + CELL / 2, b["y"] + CELL / 2, color, 12)
            self.bombs.clear()

    def stop_bombs(self):
        """ばくだんストップ: 落ちている爆弾が全部消えて、しばらく出なくなる"""
        self.bomb_stop_ms = BOMB_STOP_MS
        self.clear_bombs()

    def apply_bomb(self, x, y, demo=False):
        """爆弾が動かしているブロックにあたったとき: 減点 (0点より下にはならない)。
        demo=True (チュートリアル) のときは、音と見た目だけ"""
        g = self.game
        if not demo:
            g.score = max(0, g.score - self.penalty())
            self.bomb_hits += 1
        self.sound.play("bomb")
        self.add_popup(f"-{self.penalty()}点", WARN, x, y)
        for color, n in (((255, 140, 40), 18), ((255, 60, 40), 12), ((255, 230, 90), 8)):
            self.burst(x, y, color, n)
        self.booms.append({"x": x, "y": y, "ms": 0})

    def update_items(self, dt, demo=False):
        """落ちてくるアイテムと爆弾を動かして効果を出す。キャッチしたアイテムの種類のリストを返す"""
        caught = []
        if self.bomb_stop_ms > 0:           # ばくだんストップ中は爆弾が出ない
            self.bomb_stop_ms = max(0, self.bomb_stop_ms - dt)
        # レベル2〜4: ボーナス中と、ボーナスがおわってしばらく (ランダム) は、虹色 (ボーナス) が落ちてこない
        self.bonus_cool_ms = max(0, self.bonus_cool_ms - dt)
        if self.items and not demo:
            d = DIFFICULTY[self.difficulty]
            g = self.game
            # ボーナス中は、どのレベルでも虹色 (ボーナス) は落ちてこない。
            # レベル2〜4 は、ボーナスがおわってからもしばらく (bonus_cooldown) 落ちてこない
            resting = g.bonus_ms > 0 or (d.get("bonus_cooldown") and self.bonus_cool_ms > 0)
            after = d.get("bonus_after")
            too_early = after and g.time_left is not None and g.time_left > after
            self.items.blocked = {"rainbow"} if resting or too_early else set()
            if g.bonus_ms > 0:              # ボーナス中は爆弾が出ないので、ばくだんストップ (緑) も出さない
                self.items.blocked.add("green")
            # 鬼レベル: のこり時間が bonus_after を切ったら、ランダムなときに1回かならず虹色を落とす
            if after and not too_early:
                if self.rainbow_at is None:     # のこり何秒のときに落とすか、ここで決める
                    self.rainbow_at = random.randint(20 * 1000, after - 5 * 1000)
                if not self.rainbow_sent and not resting and g.time_left <= self.rainbow_at:
                    self.rainbow_sent = True
                    self.items.force = "rainbow"
                    self.items.timer = min(self.items.timer, 0)     # すぐに出す
        groups = [grp for grp in (self.items, self.bombs) if grp]
        for group in groups:
            # ばくだんストップ中とボーナスタイム中は爆弾が出ない (つぎの爆弾までの時間も止まる)
            if group is self.bombs and (self.bomb_stop_ms > 0 or self.game.bonus_ms > 0):
                continue
            others = [o for o in groups if o is not group]
            for ev in group.update(dt, self.game, others):
                bomb = ev["kind"] == "bomb"
                if ev["type"] == "appear":
                    self.sound.play("bomb_appear" if bomb else "appear")
                elif ev["type"] == "drop":  # 「！」のあと、ポンとあらわれる
                    self.burst(ev["x"], ev["y"], (150, 150, 165), 10)
                elif ev["type"] == "hit":
                    if bomb:
                        self.apply_bomb(ev["x"], ev["y"], demo)
                    else:
                        self.apply_item(ev["kind"], ev["x"], ev["y"], demo)
                        caught.append(ev["kind"])
                elif ev["type"] == "land":  # 積んだブロックや床: 効果なしで、ふっと消える
                    self.burst(ev["x"], ev["y"], (120, 120, 135), 8)
                    if bomb:
                        self.bombs_dodged += 1
        self.game.trail.clear()             # 通りすぎたマスの記録は毎回リセット
        return caught

    def update_particles(self, dt):
        s = dt / 1000
        for p in self.sparks:
            p["ms"] += dt
            if not p["twinkle"]:
                p["vy"] += 300 * s          # 重力
            p["x"] += p["vx"] * s
            p["y"] += p["vy"] * s
        self.sparks = [p for p in self.sparks if p["ms"] < p["life"]]
        for p in self.popups:
            p["ms"] += dt
        self.popups = [p for p in self.popups if p["ms"] < self.POPUP_MS]
        for b in self.booms:
            b["ms"] += dt
        self.booms = [b for b in self.booms if b["ms"] < self.BOOM_MS]
        # ボーナスタイム中は盤面にキラキラを降らせる
        g = self.game
        if g.bonus_ms > 0 and not g.paused:
            self.sparkle_timer += dt
            while self.sparkle_timer > 60:
                self.sparkle_timer -= 60
                self.sparks.append({"x": random.uniform(0, BOARD_W), "y": random.uniform(0, HEIGHT),
                                    "vx": 0, "vy": random.uniform(10, 50), "ms": 0,
                                    "life": random.uniform(400, 900), "color": None,
                                    "size": random.randint(2, 4), "twinkle": True})

    def draw_falling_label(self, label, color, cx, top):
        """落ちてくるものの頭の上の文字 (盤面のはしで切れないように)"""
        if top <= -20:
            return
        half = self.f_small.size(label)[0] // 2 + 4
        lx = min(max(int(cx), half), BOARD_W - half)
        self.text(self.f_small, label, color, (lx, int(top) - 8), center=True, shadow=True)

    def draw_items(self):
        t = pygame.time.get_ticks()
        if self.items:
            for it in self.items.falling:
                info = ITEM_TYPES[it["kind"]]
                cx = it["col"] * CELL + CELL / 2 + math.sin(t / 150 + it["col"]) * 2  # ふわふわゆれる
                top = it["y"] - (len(ITEM_ART) * ITEM_PX - CELL) / 2
                draw_item(self.screen, it["kind"], cx, top, ITEM_PX, t)
                self.draw_falling_label(info["label"], info["color"] or rainbow_color(t), cx, top)
        if self.bombs:
            # これから爆弾が落ちてくる列に「！」を出して知らせる
            for b in self.bombs.pending:
                if (b["warn"] // 120) % 2 == 0:
                    x = b["col"] * CELL
                    top = max(0, int(b["y"]))       # あらわれる場所から下を赤くする
                    band = pygame.Surface((CELL, HEIGHT - top), pygame.SRCALPHA)
                    band.fill((255, 60, 40, 45))
                    self.screen.blit(band, (x, top))
                    pygame.draw.polygon(self.screen, WARN, [(x + CELL // 2, top + 2), (x + 2, top + 29),
                                                            (x + CELL - 2, top + 29)])
                    self.text(self.f, "!", BG, (x + CELL // 2, top + 19), center=True)
            for b in self.bombs.falling:
                armed = b.get("armed", True)
                shake = math.sin(t / 60 + b["col"]) * 1.5 if armed else 0   # 効くときはぷるぷる
                cx = b["col"] * CELL + CELL / 2 + shake
                top = b["y"] - (len(BOMB_ART) * ITEM_PX - CELL) / 2
                draw_bomb(self.screen, cx, top, ITEM_PX, t, armed)
                self.draw_falling_label(f"-{self.penalty()}", WARN if armed else SUB, cx, top)

    BOOM_MS = 450

    def draw_booms(self):
        """爆発: 盤面が一瞬赤く光り、オレンジの輪が広がる"""
        for b in self.booms:
            k = b["ms"] / self.BOOM_MS
            if k < 0.5:
                flash = pygame.Surface((BOARD_W, HEIGHT), pygame.SRCALPHA)
                flash.fill((255, 60, 30, int(75 * (1 - k * 2))))
                self.screen.blit(flash, (0, 0))
            x, y = int(b["x"]), int(b["y"])
            pygame.draw.circle(self.screen, (255, 160, 50), (x, y), int(12 + 90 * k), 4)
            if k > 0.15:
                pygame.draw.circle(self.screen, (255, 230, 120), (x, y), int(8 + 60 * (k - 0.15)), 3)

    def draw_particles(self):
        t = pygame.time.get_ticks()
        self.screen.set_clip(pygame.Rect(0, 0, BOARD_W, HEIGHT))
        self.draw_booms()
        for p in self.sparks:
            k = 1 - p["ms"] / p["life"]
            size = max(1, int(p["size"] * (0.4 + 0.6 * k)))
            color = p["color"] or rainbow_color(t, p["x"] * 2)
            x, y = int(p["x"]), int(p["y"])
            if p["twinkle"]:                # 十字の形にキラッと光る
                pygame.draw.line(self.screen, color, (x - size, y), (x + size, y), 2)
                pygame.draw.line(self.screen, color, (x, y - size), (x, y + size), 2)
            else:
                self.screen.fill(color, (x - size // 2, y - size // 2, size, size))
        self.screen.set_clip(None)
        for p in self.popups:
            k = p["ms"] / self.POPUP_MS
            x = min(max(p["x"], 110), BOARD_W - 110)
            y = min(max(p["y"] - 40 - 50 * k, 100), HEIGHT - 30)   # 上のボーナス表示と重ならない
            color = p["color"] or rainbow_color(t)
            self.text(self.f_mid, p["text"], color, (int(x), int(y)), center=True, shadow=True)

    def draw_bonus_overlay(self):
        """ボーナスタイム中: 盤面のふちが虹色に光り、上に残り時間を出す"""
        g = self.game
        if g.bonus_ms <= 0:
            return
        t = pygame.time.get_ticks()
        for i in range(3):
            pygame.draw.rect(self.screen, rainbow_color(t, i * 40),
                             (i * 2, i * 2, BOARD_W - i * 4, HEIGHT - i * 4), 2)
        blink = g.bonus_ms > 5000 or (g.bonus_ms // 200) % 2 == 0   # 終わりぎわは点滅
        if blink:
            self.text(self.f_mid, "ボーナスタイム！", rainbow_color(t), (BOARD_W // 2, 26),
                      center=True, shadow=True)
            self.text(self.f_small, f"時間がへらない！  のこり {fmt_time(g.bonus_ms)}", TEXT,
                      (BOARD_W // 2, 56), center=True, shadow=True)

    def draw_mini(self, piece, ox, oy):
        """小さいブロック。piece は (動物, 形)"""
        if piece is None:
            return
        kind, shape = piece
        for cx, cy in SHAPES[shape]:
            self.screen.blit(animal_tile(kind, 20), (ox + cx * 20, oy + cy * 20))

    def draw_next_hold(self, y):
        px = BOARD_W + 20
        self.text(self.f, "NEXT", SUB, (px, y))
        self.draw_mini(self.game.next_preview(), px, y + 28)
        self.text(self.f, "HOLD", SUB, (px + 120, y))
        self.draw_mini(self.game.hold, px + 120, y + 28)

    # ==================================================
    # タイトル画面
    # ==================================================
    MENU = ["ゲームスタート", "あそびかた（チュートリアル）", "ランキング", "データリセット"]

    def go_title(self):
        self.state = "title"
        self.menu_index = 0
        self.collapse = None
        self.effects = []
        self.items = None
        self.bombs = None
        self.reset_play_effects()

    def key_title(self, key):
        # タイトル画面からはゲームを終われないようにしている (ESC も効かない)
        if key == pygame.K_UP:
            self.menu_index = (self.menu_index - 1) % len(self.MENU)
            self.sound.play("move")
        elif key == pygame.K_DOWN:
            self.menu_index = (self.menu_index + 1) % len(self.MENU)
            self.sound.play("move")
        elif key in (pygame.K_RETURN, pygame.K_SPACE):
            if self.menu_index == 0:
                self.go_level()
            elif self.menu_index == 1:
                self.go_tutorial()
            elif self.menu_index == 2:
                self.go_ranking(self.difficulty)
            else:
                self.go_reset()

    def update_title(self, dt):
        self.rain_timer += dt
        if self.rain_timer > 300:
            self.rain_timer = 0
            self.rain.append([random.randrange(0, WIDTH - CELL), -CELL,
                              random.choice(KINDS), random.uniform(40, 100)])
        for r in self.rain:
            r[1] += r[3] * dt / 1000
        self.rain = [r for r in self.rain if r[1] < HEIGHT]

    def draw_title(self):
        self.screen.fill(BG)
        bg = scaled_image(TITLE_BG_FILE, (WIDTH, HEIGHT))
        if bg:
            self.screen.blit(bg, (0, 0))
        for x, y, kind, _ in self.rain:
            self.screen.blit(animal_tile(kind, CELL), (x, int(y)))
        self.dim(150)

        cx = WIDTH // 2
        self.text(self.f_big, "Animal Block Remove", ACCENT, (cx, 70), center=True, shadow=True)

        # 真ん中の大きな猫 (画像があれば画像)
        draw_big_cat(self.screen, cx, 150, 9)
        # 動物の顔を並べる
        for i, kind in enumerate(KINDS):
            self.screen.blit(animal_tile(kind, CELL), (cx - 7 * 36 // 2 + i * 36 + 3, 290))

        for i, label in enumerate(self.MENU):
            y = 362 + i * 44
            rect = pygame.Rect(0, 0, 380, 42)
            rect.center = (cx, y)
            self.menu_item(rect, "menu_index", i, self.key_title)     # マウスでもえらべる
            if i == self.menu_index:
                pygame.draw.rect(self.screen, (60, 55, 30), rect, border_radius=10)
                pygame.draw.rect(self.screen, ACCENT, rect, 2, border_radius=10)
                self.text(self.f_mid, label, ACCENT, (cx, y), center=True)
            else:
                self.text(self.f_mid, label, SUB, (cx, y), center=True)

        best = {lv: v for lv, v in self.best.items() if lv in self.available_levels()}
        if any(best.values()):
            line = "ハイスコア   " + "   ".join(f"レベル{lv} {v}" for lv, v in best.items())
            if self.f_small.size(line)[0] > WIDTH - 40:     # 画面からはみ出すときは短く書く
                line = "ハイスコア  " + "  ".join(f"Lv{lv} {v}" for lv, v in best.items())
            self.text(self.f_small, line, TEXT, (cx, 540), center=True)
        self.text_with_enter(self.f_small, "↑↓ でえらぶ ／ ENTER", " で決定 ／ クリックでもOK", SUB,
                             (cx, 570))

    # ==================================================
    # レベルえらび画面
    # ==================================================
    def go_level(self):
        self.state = "level"
        self.level_index = self.difficulty - 1      # 前にえらんだレベルにカーソルを合わせる
        self.level_msg_ms = 0

    def key_level(self, key):
        levels = list(DIFFICULTY)
        if key == pygame.K_UP:
            self.level_index = (self.level_index - 1) % len(levels)
            self.sound.play("move")
        elif key == pygame.K_DOWN:
            self.level_index = (self.level_index + 1) % len(levels)
            self.sound.play("move")
        elif key in (pygame.K_RETURN, pygame.K_SPACE):
            lv = levels[self.level_index]
            if lv not in self.available_levels():   # 鬼はまだえらべない
                self.sound.play("buzz")
                self.level_msg_ms = 1800
                return
            self.difficulty = lv
            self.go_ready()
        elif key == pygame.K_ESCAPE:
            self.go_title()

    def update_level(self, dt):
        self.update_title(dt)       # 後ろで動物が降るのはタイトルと同じ
        self.level_msg_ms = max(0, self.level_msg_ms - dt)

    def draw_lock(self, cx, cy, color):
        """かぎのマーク"""
        pygame.draw.arc(self.screen, color, (cx - 9, cy - 20, 18, 22), 0, math.pi, 4)
        pygame.draw.rect(self.screen, color, (cx - 13, cy - 8, 26, 20), border_radius=4)
        pygame.draw.circle(self.screen, BG, (cx, cy + 1), 3)

    def draw_level(self):
        self.screen.fill(BG)
        for x, y, kind, _ in self.rain:
            self.screen.blit(animal_tile(kind, CELL), (x, int(y)))
        self.dim(170)
        cx = WIDTH // 2
        t = pygame.time.get_ticks()
        open_levels = self.available_levels()
        self.text(self.f_big, "レベルをえらんでね", ACCENT, (cx, 46), center=True, shadow=True)
        for i, (lv, d) in enumerate(DIFFICULTY.items()):
            rect = pygame.Rect(0, 0, 450, 100)
            rect.center = (cx, 140 + i * 110)
            self.menu_item(rect, "level_index", i, self.key_level)    # マウスでもえらべる
            chosen = i == self.level_index
            locked = lv not in open_levels
            color = (110, 110, 125) if locked else d["color"]
            pygame.draw.rect(self.screen, (45, 42, 30) if chosen else (30, 30, 48), rect, border_radius=14)
            pygame.draw.rect(self.screen, color if chosen else GRID, rect, 3 if chosen else 2,
                             border_radius=14)
            self.text(self.f_mid, f"レベル{lv}  {d['name']}", color if chosen else SUB,
                      (rect.x + 22, rect.y + 10))
            if locked:
                self.text(self.f_small, f"レベル3で {ONI_UNLOCK_SCORE}点いじょう取ると", TEXT,
                          (rect.x + 24, rect.y + 50))
                self.text(self.f_small, "あそべるようになるよ！", TEXT, (rect.x + 24, rect.y + 72))
                self.draw_lock(rect.right - 44, rect.centery, color)
                continue
            self.text(self.f, d["desc"], TEXT if chosen else SUB, (rect.x + 24, rect.y + 46))
            self.text(self.f_small, f"ハイスコア  {self.best[lv]}", SUB, (rect.x + 24, rect.y + 74))
            # 右がわに爆弾の数で「むずかしさ」を見せる
            n = d["bomb_max"]
            step = min(40, 150 // max(1, n))
            for b in range(n):
                draw_bomb(self.screen, rect.right - 36 - b * step, rect.y + 30, 3, t + b * 200)
            if n == 0:
                draw_item(self.screen, "gray", rect.right - 36, rect.y + 30, 3, t)
        if self.level_msg_ms > 0:
            self.text(self.f, f"鬼は、レベル3で {ONI_UNLOCK_SCORE}点とるとあそべるよ", WARN,
                      (cx, 556), center=True, shadow=True)
        self.text_with_enter(self.f_small, "↑↓ でえらぶ ／ ENTER", " で決定 ／ ESC でもどる", SUB,
                             (cx, 582))
        self.back_button(self.go_title)

    # ==================================================
    # スタート画面 (ルール説明 → 3,2,1 カウントダウン)
    # ==================================================
    def go_ready(self, skip_info=False):
        self.state = "ready"
        d = DIFFICULTY[self.difficulty]
        self.game = Tetris(time_limit=TIME_LIMIT_MS, time_scale=d.get("time_scale", 1.0),
                           bonus_small=d.get("bonus_small", True))
        self.collapse = None
        self.effects = []
        # ばくだんストップ (green) は爆弾が出るレベルだけ
        self.items = Items(weights={k: v["weight"] for k, v in ITEM_TYPES.items()
                                    if d["bomb_max"] or not v.get("bombs_only")})
        if d["bomb_max"]:
            self.bombs = Items(first_ms=d["bomb_first"], interval=d["bomb_interval"],
                               weights={"bomb": 1}, max_falling=d["bomb_max"],
                               speed=d.get("bomb_speed", ITEM_SPEED),
                               warn_ms=BOMB_WARN_MS, arm_y=BOMB_ARM_Y, start_y=BOMB_START_Y)
        else:
            self.bombs = None
        self.bomb_hits = 0
        self.bombs_dodged = 0
        self.bonus_cool_ms = 0
        self.rainbow_at = None      # 鬼レベル: 虹色を落とす「のこり時間」(のこり1分を切ったら決める)
        self.rainbow_sent = False   # 鬼レベル: もう虹色を落としたか
        self.time_call = None       # 「あと1分」などの知らせ (表示中のとき)
        self.reset_play_effects()
        self.ready_phase = "count" if skip_info else "info"
        self.count_ms = 3000

    def key_ready(self, key):
        if key == pygame.K_ESCAPE:
            self.go_level()
        elif self.ready_phase == "info" and key in (pygame.K_SPACE, pygame.K_RETURN):
            self.ready_phase = "count"

    def update_ready(self, dt):
        if self.ready_phase == "count":
            self.count_ms -= dt
            if self.count_ms <= -700:  # 「スタート！」を少し見せてから開始
                self.state = "play"

    def draw_ready(self):
        self.draw_board(self.game, show_piece=False)
        self.draw_side_play()
        self.dim(170)
        cx, cy = WIDTH // 2, HEIGHT // 2
        if self.ready_phase == "info":
            d = DIFFICULTY[self.difficulty]
            self.box(pygame.Rect(cx - 220, cy - 215, 440, 430), border=d["color"])
            self.text(self.f_big, "スタート", ACCENT, (cx, cy - 172), center=True)
            self.text(self.f_mid, f"レベル{self.difficulty}  {d['name']}", d["color"],
                      (cx, cy - 125), center=True)
            scale = d.get("time_scale", 1.0)
            lines = [
                ("制限時間", fmt_limit(TIME_LIMIT_MS), TEXT),
                ("1列", f"{LINE_SCORES[1]}点", TEXT),
                ("2列いじょう", f"+{MULTI_LINE_BONUS[2]}〜{MULTI_LINE_BONUS[4]}", ACCENT),
                ("十字そろい", f"{CROSS_SCORE}点！", TEXT),
            ]
            if d["bomb_max"]:
                lines.append(("ばくだん", f"-{self.penalty()}点", WARN))
            if scale != 1:
                lines.insert(1, ("時間", f"{scale:g}倍速でへる！", d["color"]))
            step, top = (36, cy - 82) if len(lines) <= 5 else (32, cy - 92)
            for i, (a, b, color) in enumerate(lines):
                y = top + i * step
                self.text(self.f_mid, a, SUB, (cx - 175, y - 16))
                self.text(self.f_mid, b, color, (cx + 5, y - 16))
            if d["bomb_max"]:
                self.text(self.f_small, "ばくだんは、動かしているブロックにあたると減点！", WARN,
                          (cx, cy + 112), center=True)
            self.button("SPACE でスタート", (cx - 130, cy + 128, 260, 44),
                        lambda: self.key_ready(pygame.K_SPACE), color=ACCENT, font=self.f_mid)
            self.link(self.f_small, "ESC でレベルえらびにもどる", SUB, (cx, cy + 192),
                      lambda: self.key_ready(pygame.K_ESCAPE), center=True)
        else:
            if self.count_ms > 0:
                n = str(int(self.count_ms // 1000) + 1)
                self.text(self.f_huge, n, ACCENT, (cx, cy), center=True, shadow=True)
            else:
                self.text(self.f_big, "スタート！", GOOD, (cx, cy), center=True, shadow=True)

    # ==================================================
    # ゲーム本番
    # ==================================================
    def key_play(self, key):
        g = self.game
        if key == pygame.K_ESCAPE:
            self.go_title()
        elif self.collapse is not None:     # くずれている間は操作できない
            return
        elif key == pygame.K_p:
            self.toggle_pause()
        elif not g.paused:
            self.controls.press(g, key)

    def toggle_pause(self):
        """一時停止 / さいかい (P キーでも、マウスでも)"""
        g = self.game
        if self.collapse is not None or g.finished:   # くずれている間は止められない
            return
        g.paused = not g.paused
        self.sound.pause_bgm(g.paused)

    def update_play(self, dt):
        if self.update_collapse(dt):        # くずれている間は時間も止まる
            return
        g = self.game
        self.update_effects(dt)
        self.update_particles(dt)
        if not g.paused:
            self.controls.update(g, dt)     # 押しっぱなしのキー
            self.update_items(dt)
            if self.bgm_delay > 0:
                self.bgm_delay -= dt
                if self.bgm_delay <= 0 and g.bonus_ms > 0:
                    self.sound.start_bgm()
        in_bonus = g.bonus_ms > 0
        before = g.time_left
        g.update(dt)
        self.update_time_call(before, g.time_left, dt)
        if in_bonus and g.bonus_ms <= 0:    # ボーナスタイムがおわった
            self.sound.stop_bgm()
            self.sound.play("bonus_end")
            self.add_popup("ボーナスおわり", TEXT, BOARD_W // 2, HEIGHT // 2)
            # レベル2〜4: しばらくはつぎのボーナスが落ちてこない
            cool = DIFFICULTY[self.difficulty].get("bonus_cooldown")
            self.bonus_cool_ms = random.randint(*cool) if cool else 0     # 何秒休むかはランダム
        if g.topped_out:
            self.start_collapse()
            return
        if g.finished:
            self.sound.stop_bgm()
            self.finish_game()

    def update_time_call(self, before, after, dt):
        """のこり時間が TIME_CALLS の時間を切った瞬間に「あと1分！」などを出す。
        時間アイテムで1分より多くもどってから、また切ったときも知らせる"""
        if self.time_call:
            self.time_call["ms"] += dt
            if self.time_call["ms"] >= TIME_CALL_MS:
                self.time_call = None
        if before is None or after is None:
            return
        for limit, text in TIME_CALLS:
            if before > limit >= after:
                self.time_call = {"text": text, "limit": limit, "ms": 0}
                self.sound.play("call")

    def draw_time_call(self):
        """ステージの左上に「あと1分！」「あと30秒！」"""
        c = getattr(self, "time_call", None)
        if not c:
            return
        ms = c["ms"]
        color = WARN if c["limit"] <= 30 * 1000 else ACCENT
        img = self.f_big.render(c["text"], True, color)
        box = pygame.Rect(0, 0, img.get_width() + 32, img.get_height() + 16)
        slide = min(1.0, ms / 180)                      # 左からすべりこむ
        box.topleft = (int(-box.width + (box.width + 10) * slide), 84)
        fade = 1.0 if ms < TIME_CALL_MS - 400 else max(0.0, (TIME_CALL_MS - ms) / 400)
        layer = pygame.Surface(box.size, pygame.SRCALPHA)
        pygame.draw.rect(layer, (12, 12, 20, 210), layer.get_rect(), border_radius=12)
        blink = (ms // 250) % 2 == 0 or ms > 1000       # 最初の1秒はチカチカ
        pygame.draw.rect(layer, (*color, 255 if blink else 90), layer.get_rect(), 3, border_radius=12)
        layer.blit(img, (16, 8))
        layer.set_alpha(int(255 * fade))
        self.screen.set_clip(pygame.Rect(0, 0, BOARD_W, HEIGHT))
        self.screen.blit(layer, box.topleft)
        self.screen.set_clip(None)

    def draw_side_play(self):
        g = self.game
        px = BOARD_W + 20
        # 残り時間 (10秒を切ると赤く点滅)
        t = g.time_left
        bonus = g.bonus_ms > 0
        now = pygame.time.get_ticks()
        color = TEXT
        if bonus:                           # ボーナス中は止まった時間が虹色に光る
            color = rainbow_color(now)
        elif t <= 10000 and (t // 250) % 2 == 0:
            color = WARN
        self.text(self.f, "のこり時間", SUB, (px, 12))
        time_img = self.text(self.f_big, fmt_time(t), color, (px, 34))
        scale = self.game.time_scale
        if scale != 1 and not bonus:       # 鬼: 時間が速くへっていることを見せる
            self.text(self.f, f"×{scale:g}", DIFFICULTY[4]["color"], (time_img.right + 10, 52))
        # 右上にいまのレベル
        d = DIFFICULTY[self.difficulty]
        tag = self.f_small.render(f"レベル{self.difficulty}", True, BG)
        pill = tag.get_rect(topright=(WIDTH - 20, 14)).inflate(16, 6)
        pygame.draw.rect(self.screen, d["color"], pill, border_radius=10)
        self.screen.blit(tag, tag.get_rect(center=pill.center))
        bar = pygame.Rect(px, 98, SIDE - 40, 10)
        pygame.draw.rect(self.screen, GRID, bar, border_radius=5)
        fill = bar.copy()
        fill.width = int(bar.width * min(1, t / TIME_LIMIT_MS))   # 時間がふえても枠からはみ出さない
        bar_color = rainbow_color(now) if bonus else (WARN if t <= 10000 else GOOD)
        pygame.draw.rect(self.screen, bar_color, fill, border_radius=5)

        self.draw_next_hold(125)

        # 「レベル」は難易度の名前に使うので、落ちる速さは「スピード」と表示する
        rows = [("スコア", g.score), ("ライン", g.lines), ("スピード", g.level),
                ("ハイスコア", self.best[self.difficulty])]
        for i, (label, val) in enumerate(rows):
            y = 235 + i * 34
            self.text(self.f, label, SUB, (px, y))
            self.text(self.f_mid, str(val), TEXT, (px + 105, y - 6))

        # いま効いているもの (ばくだんストップ・ボーナスブロック)
        if self.bomb_stop_ms > 0:
            self.text(self.f_small, f"ばくだんストップ  のこり {fmt_time(self.bomb_stop_ms)}",
                      ITEM_TYPES["green"]["color"], (px, 368))
        elif bonus:
            msg = "ボーナス中は ばくだんなし！" if self.bombs else "ボーナス中は小さいブロック！"
            self.text(self.f_small, msg, rainbow_color(now), (px, 368))
        elif self.bonus_cool_ms > 0 and self.state == "play":
            self.text(self.f_small, "ボーナスは おやすみ中", SUB, (px, 368))
        elif DIFFICULTY[self.difficulty].get("bonus_after") and t > DIFFICULTY[self.difficulty]["bonus_after"]:
            self.text(self.f_small, "ボーナスは のこり1分から！", SUB, (px, 368))

        for i, s in enumerate(HELP_LINES):
            if s.startswith("P ") and self.state == "play":     # 「一時停止」はクリックでもできる
                self.link(self.f_small, s, SUB, (px, 400 + i * 26), self.toggle_pause)
            else:
                self.text(self.f_small, s, SUB, (px, 400 + i * 26))

    def draw_play(self):
        self.draw_board(self.game, show_piece=self.collapse is None)
        self.draw_items()
        self.draw_bonus_overlay()
        self.draw_side_play()
        self.draw_effects()
        self.draw_particles()
        self.draw_time_call()
        self.draw_collapse()
        if self.game.paused:
            self.dim(160, pygame.Rect(0, 0, BOARD_W, HEIGHT))
            self.text(self.f_big, "一時停止", TEXT, (BOARD_W // 2, HEIGHT // 2 - 60), center=True)
            self.button("さいかい（P）", (BOARD_W // 2 - 110, HEIGHT // 2, 220, 44),
                        self.toggle_pause, font=self.f_mid)
            self.button("タイトルへ（ESC）", (BOARD_W // 2 - 110, HEIGHT // 2 + 58, 220, 40),
                        self.go_title, color=SUB)

    # ==================================================
    # 結果
    # ==================================================
    def finish_game(self):
        """ゲームがおわったとき: ランキングに入るか、鬼レベルがかいほうされるかを調べる"""
        g, lv = self.game, self.difficulty
        self.new_record = g.score > self.ranking.best(lv)
        self.rank_place = self.ranking.place(lv, g.score)     # None ならランキング外
        self.oni_new = False
        if lv == 3 and g.score >= ONI_UNLOCK_SCORE and not self.ranking.oni_unlocked:
            self.ranking.oni_unlocked = True
            self.ranking.save()
            self.oni_new = True
        self.go_result()

    def go_result(self):
        self.state = "result"
        self.result_ms = 0          # 結果画面に入ってからの時間

    def key_result(self, key):
        if self.result_ms < 800:    # 連打で一瞬で飛ばさないように少し待つ
            return
        if key in (pygame.K_SPACE, pygame.K_RETURN):
            if self.rank_place:
                self.go_name()
            else:
                self.go_ranking(self.difficulty, after_game=True)
        elif key == pygame.K_ESCAPE:
            if self.rank_place:     # ランクインしたときは名前を入れてからにする
                self.go_name()
            else:
                self.go_title()

    def update_result(self, dt):
        self.result_ms += dt        # 時間切れでタイトルにもどることはない

    def draw_result(self):
        g = self.game
        self.draw_board(g, show_piece=False)
        self.draw_side_play()
        self.dim(180)
        cx, cy = WIDTH // 2, HEIGHT // 2
        d = DIFFICULTY[self.difficulty]
        self.box(pygame.Rect(cx - 215, cy - 200, 430, 400), border=d["color"])

        title = "タイムアップ！" if g.time_up else "ゲームオーバー"
        self.text(self.f_big, title, ACCENT, (cx, cy - 155), center=True)
        self.text(self.f, f"レベル{self.difficulty}  {d['name']}", d["color"], (cx, cy - 113), center=True)
        self.text(self.f_mid, f"スコア  {g.score}", TEXT, (cx, cy - 75), center=True)
        self.text(self.f, f"消したライン  {g.lines}   十字そろい  {g.crosses}", TEXT,
                  (cx, cy - 39), center=True)
        if d["bomb_max"]:
            self.text(self.f, f"ばくだんにあたった  {self.bomb_hits}回", WARN, (cx, cy - 11), center=True)
        t = pygame.time.get_ticks()
        if self.rank_place:
            msg = "★ ハイスコア更新！ ★" if self.new_record else f"★ ランキング {self.rank_place}位 ★"
            self.text(self.f_mid, msg, GOOD, (cx, cy + 27), center=True)
        else:
            self.text(self.f, f"ハイスコア  {self.best[self.difficulty]}", SUB, (cx, cy + 27), center=True)
        if self.oni_new:
            self.text(self.f, "鬼レベルが あそべるようになった！", DIFFICULTY[4]["color"]
                      if (t // 300) % 2 else TEXT, (cx, cy + 67), center=True)

        space = lambda: self.key_result(pygame.K_SPACE)
        if self.rank_place:
            self.button("SPACE ：名前を入れる", (cx - 140, cy + 100, 280, 42), space)
        else:
            self.button("SPACE ：ランキングを見る", (cx - 140, cy + 100, 280, 42), space)
            self.button("ESC ：タイトルにもどる", (cx - 140, cy + 150, 280, 38),
                        lambda: self.key_result(pygame.K_ESCAPE), color=SUB)

    # ==================================================
    # 名前入力 (ランクインしたとき)
    # ==================================================
    def go_name(self):
        self.state = "name"
        self.name = ""
        self.name_btn = 1           # えらんでいるボタン (0 = けす, 1 = けってい)
        self.ime_text = ""          # 日本語入力で変換している途中の文字
        self.last_text_ms = -10**6  # 最後にキーボードから文字が入った時刻
        if WEB and self.web_name is None:
            try:                    # ブラウザの入力らんを使う (日本語入力がそのまま使える)
                self.web_name = WebNameInput()
            except Exception as e:
                print(f"ブラウザの入力らんを作れませんでした: {e}")
        if self.web_name:
            self.web_name.set_value("")
        self.start_ime()

    def text_name(self, text):
        """キーボードで打った文字 (日本語入力で決まった文字もここに来る)"""
        self.ime_text = ""
        self.last_text_ms = pygame.time.get_ticks()
        text = "".join(c for c in text if c.isprintable() and not c.isspace() and self.can_show(c))
        if not text:
            return
        room = NAME_MAX - len(self.name)
        if room <= 0:
            self.sound.play("buzz")
            return
        self.name += text[:room]
        self.sound.play("click")

    def name_add(self, ch):
        """文字を1つ足す (キーボードの文字入力が使えないパソコン用)"""
        if len(self.name) >= NAME_MAX:
            self.sound.play("buzz")
            return
        self.set_name(self.name + ch)
        self.sound.play("click")

    def set_name(self, s):
        """名前を書きかえる (ブラウザ版は入力らんの文字も同じにする)"""
        self.name = s
        if self.web_name:
            self.web_name.set_value(s)

    def name_button(self):
        """えらんでいるボタン (けす / けってい) を押す"""
        if NAME_BUTTONS[self.name_btn] == "けす":
            self.set_name(self.name[:-1])
            self.sound.play("click")
        else:
            self.name_done()

    def name_done(self):
        self.stop_ime()
        if self.web_name:
            self.web_name.hide()
        self.ime_text = ""
        name = self.name.strip() or "ななし"
        rank = self.ranking.add(self.difficulty, name, self.game.score)
        self.ranking.save()
        self.go_ranking(self.difficulty, highlight=rank, after_game=True)

    def key_name(self, key):
        # 日本語入力で変換している途中のキー (矢印・ENTER・けす) は、日本語入力にまかせる
        if self.ime_text:
            return
        # 変換を決めた ENTER が、ボタンの ENTER にもなってしまわないようにする
        if key == pygame.K_RETURN and pygame.time.get_ticks() - self.last_text_ms < 200:
            return
        if key in (pygame.K_LEFT, pygame.K_RIGHT):      # 「けす」と「けってい」を切りかえ
            self.name_btn = 1 - self.name_btn
        elif key == pygame.K_RETURN:
            self.name_button()
        elif key == pygame.K_BACKSPACE:
            self.set_name(self.name[:-1])
        elif key == pygame.K_ESCAPE:
            self.name_done()
        elif not getattr(self, "ime_on", False):
            # 文字入力が使えないパソコンでは、A〜Z・0〜9 のキーだけ受けつける
            if pygame.K_a <= key <= pygame.K_z:
                self.name_add(chr(key).upper())
            elif pygame.K_0 <= key <= pygame.K_9:
                self.name_add(chr(key))

    def update_name(self, dt):
        if self.web_name:           # ブラウザ版: ブラウザの入力らんに打った文字を読む
            self.update_web_name()

    def update_web_name(self):
        w = self.web_name
        w.show(NAME_BOX)            # 名前の欄の上に入力らんを重ねる (ブラウザの大きさが変わっても合わせる)
        if w.composing():           # 変換している途中はさわらない
            return
        raw = w.value()
        clean = "".join(c for c in raw if c.isprintable() and not c.isspace() and self.can_show(c))
        clean = clean[:NAME_MAX]
        if clean != raw:            # 長すぎる・使えない文字は入れない
            w.set_value(clean)
            self.sound.play("buzz")
        if clean != self.name:
            if len(clean) > len(self.name):
                self.sound.play("click")
            self.name = clean
        if w.take_key("enter") or w.take_key("esc"):
            self.name_done()

    def draw_name(self):
        self.screen.fill(BG)
        cx = WIDTH // 2
        t = pygame.time.get_ticks()
        d = DIFFICULTY[self.difficulty]
        self.text(self.f_big, f"ランクイン！ {self.rank_place}位", ACCENT, (cx, 120), center=True, shadow=True)
        self.text(self.f, f"レベル{self.difficulty} {d['name']}   スコア {self.game.score}", d["color"],
                  (cx, 168), center=True)
        self.text(self.f, "名前を入れてね（ひらがな・カタカナ・漢字もOK）", TEXT, (cx, 232), center=True)
        # 名前の欄
        box = NAME_BOX
        pygame.draw.rect(self.screen, (30, 30, 48), box, border_radius=12)
        pygame.draw.rect(self.screen, ACCENT, box, 3, border_radius=12)
        # ブラウザ版は、上に重ねたブラウザの入力らんが文字を見せるので、ここでは描かない
        if not self.web_name:
            # 決まった文字 + 変換中の文字 (下線つき) + カーソル
            done = self.f_mid.render(self.name, True, TEXT)
            editing = self.f_mid.render(self.ime_text, True, ACCENT)
            cursor = "＿" if (t // 400) % 2 == 0 and len(self.name) < NAME_MAX and not self.ime_text else ""
            cur = self.f_mid.render(cursor, True, TEXT)
            w = done.get_width() + editing.get_width() + cur.get_width()
            x = box.centerx - w // 2
            y = box.centery - done.get_height() // 2
            self.screen.blit(done, (x, y))
            x += done.get_width()
            if self.ime_text:
                self.screen.blit(editing, (x, y))
                pygame.draw.line(self.screen, ACCENT, (x, y + editing.get_height() - 4),
                                 (x + editing.get_width(), y + editing.get_height() - 4), 2)
                x += editing.get_width()
            self.screen.blit(cur, (x, y))
        self.text(self.f_small, f"{len(self.name)}/{NAME_MAX}", SUB, (box.right + 8, box.centery - 10))

        # けす / けってい
        for i, label in enumerate(NAME_BUTTONS):
            r = pygame.Rect(0, 0, 150, 46)
            r.center = (cx - 90 + i * 180, 372)
            self.menu_item(r, "name_btn", i, lambda _key: self.name_button())   # クリックでも押せる
            sel = self.name_btn == i
            base = GOOD if label == "けってい" else SUB
            pygame.draw.rect(self.screen, (40, 60, 40) if label == "けってい" else (40, 40, 55), r,
                             border_radius=10)
            pygame.draw.rect(self.screen, ACCENT if sel else base, r, 3 if sel else 2, border_radius=10)
            self.text(self.f_mid, label, base, r.center, center=True)
        self.text_with_enter(self.f_small, "← → でえらぶ ／ ENTER", " で決定 ／ クリックでもOK", SUB,
                             (cx, 560))

    # ==================================================
    # データリセット (保存してあるデータをけす)
    # ==================================================
    RESET_MENU = [
        ("鬼レベルを ロックにもどす", "鬼レベルが、またえらべなくなります", "oni"),
        ("ランキングを ぜんぶけす", "全レベルのランキングとハイスコアがきえます", "rank"),
        ("ぜんぶ はじめの状態にもどす", "鬼レベルのロックとランキングを両方もどします", "all"),
        ("もどる", "タイトルにもどります", "back"),
    ]

    def go_reset(self):
        self.state = "reset"
        self.reset_index = len(self.RESET_MENU) - 1     # まちがえないよう「もどる」から始める
        self.reset_confirm = None       # 「ほんとうに？」と聞いている項目
        self.reset_yes = False          # 「はい」をえらんでいるか (はじめは「いいえ」)
        self.reset_msg_ms = 0

    def key_reset(self, key):
        if self.reset_confirm is not None:          # 「ほんとうにけしますか？」
            if key in (pygame.K_LEFT, pygame.K_RIGHT):
                self.reset_yes = not self.reset_yes
                self.sound.play("move")
            elif key in (pygame.K_RETURN, pygame.K_SPACE):
                if self.reset_yes:
                    action = self.RESET_MENU[self.reset_confirm][2]
                    {"oni": self.ranking.reset_oni, "rank": self.ranking.clear_rankings,
                     "all": self.ranking.reset_all}[action]()
                    if self.difficulty not in self.available_levels():
                        self.difficulty = 1
                    self.sound.play("defuse")
                    self.reset_msg_ms = 1800
                self.reset_confirm = None
            elif key == pygame.K_ESCAPE:
                self.reset_confirm = None
            return
        if key == pygame.K_UP:
            self.reset_index = (self.reset_index - 1) % len(self.RESET_MENU)
            self.sound.play("move")
        elif key == pygame.K_DOWN:
            self.reset_index = (self.reset_index + 1) % len(self.RESET_MENU)
            self.sound.play("move")
        elif key in (pygame.K_RETURN, pygame.K_SPACE):
            if self.RESET_MENU[self.reset_index][2] == "back":
                self.go_title()
            else:
                self.reset_confirm = self.reset_index
                self.reset_yes = False
        elif key == pygame.K_ESCAPE:
            self.go_title()

    def reset_answer(self, yes):
        """「ほんとうに？」で はい / いいえ をクリックしたとき"""
        self.reset_yes = yes
        self.key_reset(pygame.K_RETURN)

    def update_reset(self, dt):
        self.update_title(dt)
        self.reset_msg_ms = max(0, self.reset_msg_ms - dt)

    def draw_reset(self):
        self.screen.fill(BG)
        for x, y, kind, _ in self.rain:
            self.screen.blit(animal_tile(kind, CELL), (x, int(y)))
        self.dim(185)
        cx = WIDTH // 2
        self.text(self.f_big, "データリセット", ACCENT, (cx, 46), center=True, shadow=True)
        oni = "かいほうずみ" if self.ranking.oni_unlocked else "ロック中"
        count = sum(len(r) for r in self.ranking.lists.values())
        self.text(self.f, f"いま：鬼レベル {oni} ／ ランキング {count}人", SUB, (cx, 92), center=True)
        for i, (label, desc, _) in enumerate(self.RESET_MENU):
            r = pygame.Rect(0, 0, 460, 78)
            r.center = (cx, 160 + i * 92)
            self.menu_item(r, "reset_index", i, self.key_reset)       # マウスでもえらべる
            sel = i == self.reset_index
            pygame.draw.rect(self.screen, (60, 40, 40) if sel and i < 3 else
                             (45, 42, 30) if sel else (30, 30, 48), r, border_radius=12)
            pygame.draw.rect(self.screen, (WARN if i < 3 else ACCENT) if sel else GRID, r,
                             3 if sel else 2, border_radius=12)
            self.text(self.f_mid, label, TEXT if sel else SUB, (r.x + 22, r.y + 8))
            self.text(self.f_small, desc, SUB, (r.x + 24, r.y + 48))
        if self.reset_msg_ms > 0:
            self.text(self.f, "けしました", GOOD, (cx, 548), center=True, shadow=True)
        self.text_with_enter(self.f_small, "↑↓ でえらぶ ／ ENTER", " で決定 ／ ESC でもどる", SUB,
                             (cx, 582))
        if self.reset_confirm is not None:         # 「ほんとうに？」の小さい画面
            self.hits = []      # 後ろのメニューはクリックできないようにする
            self.dim(150)
            box = pygame.Rect(0, 0, 440, 210)
            box.center = (cx, HEIGHT // 2)
            self.box(box, border=WARN)
            self.text(self.f_mid, self.RESET_MENU[self.reset_confirm][0], TEXT, (cx, box.y + 42), center=True)
            self.text(self.f_mid, "ほんとうに けしますか？", WARN, (cx, box.y + 84), center=True)
            self.text(self.f_small, "けしたものは もとにもどせません", SUB, (cx, box.y + 116), center=True)
            for j, (label, yes) in enumerate((("はい", True), ("いいえ", False))):
                b = pygame.Rect(0, 0, 150, 42)
                b.center = (cx - 90 + j * 180, box.y + 166)
                self.hit(b, lambda yes=yes: self.reset_answer(yes),
                         lambda yes=yes: setattr(self, "reset_yes", yes))
                sel = self.reset_yes == yes
                pygame.draw.rect(self.screen, (70, 40, 40) if yes else (40, 40, 55), b, border_radius=10)
                pygame.draw.rect(self.screen, ACCENT if sel else GRID, b, 3 if sel else 2, border_radius=10)
                self.text(self.f_mid, label, WARN if yes else TEXT, b.center, center=True)

    # ==================================================
    # ランキング画面
    # ==================================================
    def go_ranking(self, level, highlight=None, after_game=False):
        self.state = "ranking"
        self.rank_level = level
        self.rank_highlight = highlight     # 光らせる順位 (いま入ったところ)
        self.rank_after_game = after_game
        if highlight:
            self.sound.play("rankin")

    def key_ranking(self, key):
        levels = self.available_levels()
        if key in (pygame.K_LEFT, pygame.K_RIGHT):      # ← → でレベル1から順に切りかえ
            i = levels.index(self.rank_level) if self.rank_level in levels else 0
            self.rank_level = levels[(i + (1 if key == pygame.K_RIGHT else -1)) % len(levels)]
            self.sound.play("click")
        elif self.rank_after_game:
            if key in (pygame.K_SPACE, pygame.K_RETURN):
                self.go_ready(skip_info=True)       # 遊んだレベルでもう一度
            elif key == pygame.K_ESCAPE:
                self.go_title()
        elif key in (pygame.K_ESCAPE, pygame.K_SPACE, pygame.K_RETURN):
            self.go_title()

    def update_ranking(self, dt):
        self.update_title(dt)

    def draw_ranking(self):
        self.screen.fill(BG)
        for x, y, kind, _ in self.rain:
            self.screen.blit(animal_tile(kind, CELL), (x, int(y)))
        self.dim(185)
        cx = WIDTH // 2
        t = pygame.time.get_ticks()
        self.text(self.f_big, "ランキング", ACCENT, (cx, 40), center=True, shadow=True)
        # レベルのタブ
        levels = self.available_levels()
        tab_w = min(150, (WIDTH - 70) // len(levels))      # 左右に ◀ ▶ を出すすき間をあける
        x0 = cx - tab_w * len(levels) // 2
        short = any(self.f_small.size(f"レベル{lv} {DIFFICULTY[lv]['name']}")[0] > tab_w - 14 for lv in levels)
        for i, lv in enumerate(levels):
            d = DIFFICULTY[lv]
            r = pygame.Rect(x0 + i * tab_w + 3, 76, tab_w - 6, 34)
            self.hit(r, lambda lv=lv: self.rank_tab(lv))             # タブをクリックで切りかえ
            on = lv == self.rank_level
            pygame.draw.rect(self.screen, d["color"] if on else (30, 30, 48), r, border_radius=8)
            label = f"{'Lv' if short else 'レベル'}{lv} {d['name']}"   # 1つでも入らなければ全部短く
            self.text(self.f_small, label, BG if on else SUB, r.center, center=True)
        rows = self.ranking.lists[self.rank_level]
        if not rows:
            self.text(self.f, "まだだれも記録がないよ", SUB, (cx, 280), center=True)
        medal = {1: (255, 210, 90), 2: (200, 205, 215), 3: (215, 145, 90)}
        for i in range(RANK_SIZE):
            y = 128 + i * 40
            r = pygame.Rect(cx - 220, y, 440, 36)
            if i < len(rows):
                # 光らせるのは、いま入ったレベルのランキングを見ているときだけ
                hl = self.rank_highlight == i + 1 and self.rank_level == self.difficulty
                if hl:                      # いま入った順位は虹色に光る
                    pygame.draw.rect(self.screen, rainbow_color(t, 0, 60, 45), r, border_radius=8)
                    pygame.draw.rect(self.screen, rainbow_color(t), r, 2, border_radius=8)
                elif i % 2 == 0:
                    pygame.draw.rect(self.screen, (30, 30, 48), r, border_radius=8)
                color = medal.get(i + 1, TEXT)
                self.text(self.f_mid, f"{i + 1}", color, (r.x + 34, r.centery), center=True)
                name = self.f_mid.render(rows[i]["name"], True, TEXT)
                self.screen.blit(name, name.get_rect(midleft=(r.x + 80, r.centery)))
                score = self.f_mid.render(str(rows[i]["score"]), True, color)
                self.screen.blit(score, score.get_rect(midright=(r.right - 16, r.centery)))
        # タブの左右に ◀ ▶ (← → で切りかえられることを見せる)
        self.link(self.f_mid, "◀", SUB, (x0 - 14, 93), lambda: self.key_ranking(pygame.K_LEFT), center=True)
        self.link(self.f_mid, "▶", SUB, (x0 + tab_w * len(levels) + 14, 93),
                  lambda: self.key_ranking(pygame.K_RIGHT), center=True)
        if self.ranking_saved_ok():
            self.text(self.f_small, "← → か タブのクリックで レベルをかえる", SUB, (cx, 538), center=True)
        else:
            self.text(self.f_small, "※ランキングをファイルに保存できませんでした", WARN, (cx, 538),
                      center=True)
        if self.rank_after_game:
            self.button(f"SPACE ：レベル{self.difficulty}でもう一度", (cx - 262, 556, 280, 38),
                        lambda: self.key_ranking(pygame.K_SPACE))
            self.button("ESC ：タイトルへ", (cx + 28, 556, 234, 38),
                        lambda: self.key_ranking(pygame.K_ESCAPE), color=SUB)
        else:
            self.button("ESC ：もどる", (cx - 100, 556, 200, 38),
                        lambda: self.key_ranking(pygame.K_ESCAPE), color=SUB)

    def rank_tab(self, lv):
        """ランキングのタブをクリックしたとき"""
        if lv != self.rank_level:
            self.rank_level = lv
            self.sound.play("click")

    def ranking_saved_ok(self):
        return self.ranking.save_ok

    # ==================================================
    # チュートリアル
    # ==================================================
    def go_tutorial(self):
        self.state = "tutorial"
        self.game = Tetris(time_limit=None, gravity_ms=1200)  # ゆっくり落ちる
        self.collapse = None
        self.effects = []
        self.items = None
        self.bombs = None           # チュートリアルでは爆弾は出ない
        self.reset_play_effects()
        self.items_got = 0          # チュートリアルでキャッチしたアイテムの種類の数
        self.item_left = []         # まだキャッチしていないアイテムの種類
        self.pauses = 0             # P を押した回数
        self.bombs_dodged = 0
        self.difficulty = max(self.difficulty, 1)
        self.step = 0
        self.step_done_ms = 0       # 「できた！」表示の残り時間
        self.start_step()

    def snapshot(self):
        return dict(self.game.stats, lines=self.game.lines, crosses=self.game.crosses,
                    items_got=self.items_got, collapses=self.collapses,
                    dodges=self.bombs_dodged, pauses=self.pauses)

    def start_step(self):
        self.step_base = self.snapshot()
        self.items = None
        self.bombs = None
        self.game.paused = False
        self.controls.reset()
        if TUTORIAL_STEPS[self.step].get("setup"):
            self.setup_practice()
        elif TUTORIAL_STEPS[self.step]["check"] is None:
            self.game.clear_board()     # 最後のページはまっさらな盤面で

    def setup_practice(self):
        """練習用の盤面を作る"""
        g = self.game
        g.clear_board()
        kind = TUTORIAL_STEPS[self.step]["setup"]
        bottom = ROWS - 1
        if kind == "line":
            # 一番下の列に4マスのすきまを作り、うさぎ(I)ブロックを出す
            g.board[bottom] = [None if 3 <= x <= 6 else random.choice(KINDS) for x in range(COLS)]
            g.current = Piece("I")
        elif kind == "cross":
            # 一番下にねこを1つ置き、その上にねこ(T)ブロックを落とすと ＋ になる
            others = [k for k in KINDS if k != "T"]
            g.board[bottom] = [random.choice(others) if x in (0, 1, 7, 8) else None
                               for x in range(COLS)]
            g.board[bottom][4] = "T"
            g.current = Piece("T")
        elif kind == "items":
            # 全しゅるいのアイテムを、まだ取っていないものから順番に落とす
            self.item_left = list(ITEM_TYPES)
            self.items = Items(first_ms=700, interval=(1000, 1500), choices=self.item_left)
        elif kind == "bombs":
            # 本番と同じように「！」で知らせてから爆弾を1つずつ落とす (チュートリアルでは減点なし)
            self.bombs = Items(first_ms=600, interval=(900, 1400), weights={"bomb": 1},
                               warn_ms=BOMB_WARN_MS, arm_y=BOMB_ARM_Y, start_y=BOMB_START_Y)
        elif kind == "stack":
            # 下半分くらいまで積んでおき、すぐ一番上まで届くようにする。
            # 各段に1つすきまを空けてラインが消えないようにし、
            # となり同士がちがう動物になる並べ方で十字もできないようにしている
            for y in range(8, ROWS):
                gap = (y * 3) % COLS
                g.board[y] = [None if x == gap else KINDS[(x + 2 * y) % len(KINDS)]
                              for x in range(COLS)]
        for y in range(ROWS):
            g.ids[y] = [g.new_id() if c else None for c in g.board[y]]
        self.practice_locks = g.stats["locks"]

    def key_tutorial(self, key):
        last = self.step == len(TUTORIAL_STEPS) - 1
        if key == pygame.K_ESCAPE:
            self.go_title()
        elif last and key in (pygame.K_SPACE, pygame.K_RETURN):
            self.go_level()
        elif self.collapse is not None:       # くずれている間は操作できない
            return
        elif key == pygame.K_RETURN:          # とばす
            self.next_step()
        elif key == pygame.K_p and not last:  # 一時停止 (本番と同じ)
            self.game.paused = not self.game.paused
            self.pauses += 1
        elif not last and not self.game.paused:
            self.controls.press(self.game, key)

    def next_step(self):
        self.step = min(self.step + 1, len(TUTORIAL_STEPS) - 1)
        self.step_done_ms = 0
        self.start_step()

    def update_tutorial(self, dt):
        g = self.game
        step = TUTORIAL_STEPS[self.step]
        if step["check"] is None:     # 最後のページ
            return
        if self.update_collapse(dt):
            return
        self.update_effects(dt)
        self.update_particles(dt)
        if not g.paused:
            self.controls.update(g, dt)
            for kind in self.update_items(dt, demo=True):
                if kind in self.item_left:
                    self.item_left.remove(kind)
                    self.items_got += 1
        g.update(dt)
        if g.topped_out:              # 本番と同じく、積み上がったらくずれる
            self.start_collapse()
            return

        if self.step_done_ms > 0:
            self.step_done_ms -= dt
            if self.step_done_ms <= 0:
                self.next_step()
            return

        now = self.snapshot()
        delta = {k: now[k] - self.step_base[k] for k in now}
        if step["check"](delta):
            self.step_done_ms = 1000
            for group in (self.items, self.bombs):
                if group:
                    group.clear()
        elif step.get("retry") and g.stats["locks"] > self.practice_locks:
            self.setup_practice()       # できなかったらやり直し

    def draw_item_checklist(self, x, y):
        """アイテム練習: 5しゅるいのうち、どれを取ったかの一覧"""
        t = pygame.time.get_ticks()
        for i, (kind, it) in enumerate(ITEM_TYPES.items()):
            row = y + i * 28
            got = kind not in self.item_left
            draw_item(self.screen, kind, x + 12, row, 2, t)
            color = (it["color"] or rainbow_color(t)) if got else SUB
            self.text(self.f, it["title"], color, (x + 34, row - 1))
            if got:                     # 取ったものにはチェックマーク
                cx, cy = x + 212, row + 12
                pygame.draw.lines(self.screen, GOOD, False,
                                  [(cx - 8, cy), (cx - 3, cy + 6), (cx + 8, cy - 7)], 4)

    def draw_tutorial(self):
        g = self.game
        step = TUTORIAL_STEPS[self.step]
        last = step["check"] is None
        self.draw_board(g, show_piece=not last and self.collapse is None)
        self.draw_items()
        self.draw_effects()
        self.draw_particles()
        self.draw_collapse()
        px = BOARD_W + 20

        self.text(self.f, f"チュートリアル  {self.step + 1} / {len(TUTORIAL_STEPS)}", SUB, (px, 12))
        # 進み具合のバー (ステップ数に合わせて幅を決める)
        n = len(TUTORIAL_STEPS)
        slot = (SIDE - 40) // n
        for i in range(n):
            color = ACCENT if i <= self.step else GRID
            pygame.draw.rect(self.screen, color, (px + i * slot, 42, slot - 5, 6), border_radius=3)

        if not last:
            self.draw_next_hold(62)

        top = 62 if last else 160
        # 長いタイトルはパネルからはみ出さないよう小さい文字にする
        title_font = self.f_mid if self.f_mid.size(step["title"])[0] <= SIDE - 30 else self.f
        self.text(title_font, step["title"], ACCENT, (px, top + (0 if title_font is self.f_mid else 6)))
        lines = wrap_text(self.f, step["text"], SIDE - 40)
        for i, line in enumerate(lines):
            self.text(self.f, line, TEXT, (px, top + 45 + i * 28))

        below = top + 55 + len(lines) * 28
        if step.get("setup") == "items":
            self.draw_item_checklist(px, below)
        elif step.get("setup") == "bombs":
            done = min(3, self.bombs_dodged - self.step_base["dodges"])
            t = pygame.time.get_ticks()
            for i in range(3):          # よけた数を爆弾の絵で見せる
                draw_bomb(self.screen, px + 20 + i * 46, below, 3, t, armed=i >= done)
                if i < done:
                    cx, cy = px + 20 + i * 46, below + 22
                    pygame.draw.lines(self.screen, GOOD, False,
                                      [(cx - 10, cy), (cx - 3, cy + 8), (cx + 11, cy - 9)], 5)
            self.text(self.f, f"よけた  {done} / 3", TEXT, (px, below + 46))

        if last:
            self.link(self.f, "SPACE ：ゲームスタート", GOOD, (px, HEIGHT - 80),
                      lambda: self.key_tutorial(pygame.K_SPACE))
            self.link(self.f, "ESC ：タイトルへ", SUB, (px, HEIGHT - 50),
                      lambda: self.key_tutorial(pygame.K_ESCAPE))
            # 盤面側にはまとめの絵 (画像があれば画像)
            self.dim(120, pygame.Rect(0, 0, BOARD_W, HEIGHT))
            draw_big_cat(self.screen, BOARD_W // 2, 170, 10)
            self.text(self.f_big, "がんばって！", ACCENT, (BOARD_W // 2, 360), center=True, shadow=True)
        else:
            self.link(self.f_small, "ENTER ：この説明をとばす", SUB, (px, HEIGHT - 52),
                      lambda: self.key_tutorial(pygame.K_RETURN))
            self.link(self.f_small, "ESC ：タイトルへ", SUB, (px, HEIGHT - 28),
                      lambda: self.key_tutorial(pygame.K_ESCAPE))

        if g.paused and not last:
            self.dim(160, pygame.Rect(0, 0, BOARD_W, HEIGHT))
            self.text(self.f_big, "一時停止", TEXT, (BOARD_W // 2, HEIGHT // 2 - 20), center=True)
            self.text(self.f, "P でさいかい", SUB, (BOARD_W // 2, HEIGHT // 2 + 30), center=True)

        if self.step_done_ms > 0:
            self.text(self.f_big, "できた！", GOOD, (BOARD_W // 2, HEIGHT // 2), center=True, shadow=True)


# pygbag はこのファイルをそのまま実行するので、if __name__ == "__main__" で囲まない
asyncio.run(App().run())
