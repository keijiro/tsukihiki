"""Tune, words and changes, all written as if in C major / A minor.

The people of a dark inlet throw a rope around the moon and haul it closer, because its light is beautiful. The closer it comes,
the higher the tide. Nobody lets go.

Keys: the water rises. The first round is in B flat (-2), the second in B (-1), the last chorus in D flat (+1).
The verse comes down (A G F# F in the bass, the moon), the chorus climbs (F G G# A, the tide).
The refrain is ひいて ひいて: 曳いて, haul the moon in - and once, in the quiet chorus, 引いて, addressed to the tide: go out.
The moon is a synthesizer. It starts as three distant notes, learns the refrain, and is the only one left singing it.
The kana are spelt as they are sung (particles わ and え); WORDS holds the proper text.
"""
K1, K2, K3 = -2, -1, 1

# ---- changes ---------------------------------------------------------------------------------------------------------
INTRO = "Fmaj7 | G6 | Fmaj7 | E7"
RIFF_CH = "Am7 | Fmaj7 | Dm7 | E7"
VERSE = "Am7 | Am7/G | D9/F# | Fmaj7 | Am7 | Am7/G | F#m7b5 | Fmaj7:2 E7:2"
PRE = "Dm9 | Em7 | Am7 | D9/F# | Fmaj7 | Fmin6 | G13sus | G9"
CH_8 = "Fmaj7 | G6 | Em7 | Am7 | Fmaj7 | G6 | G#dim7 |"
CH_12 = CH_8 + " Am7:2 C9:2 | Fmaj7 | G6 | E7/G# | A7"
CH_1 = CH_12 + " | Dm7 | G | C6 | F9"                      # F9 is the V of the verse a semitone higher
CH_2 = CH_12 + " | Dm7 | G | C6 | E7"
CH_X = CH_12 + " | Dm7 | G | Am7 | D9/F# | Dm7/F | G | C6 | C6"
SOLO = "Am7 | Fmaj7 | Dm7 | E7 | Am7 | Fmaj7 | Bm7b5:2 E7:2 | A7b9"
BRIDGE = "Dm9 | G13sus | Em7 | Am9 | Dm9 | E7 | Am7 | Am7/G | F#m7b5 | Fmaj7 | Dm9 | Em7 | Fmaj7 | Fmin6 | G13sus | G13sus"
QUIET = CH_8 + " Am7 | A13sus | A7"                         # A7 is the G7 of the last chorus
OUTRO = "Fmaj7 | G6 | Em7 | Am7 | Fmaj7 | G6 | Em7 | Am7 | Fmaj7 | G6 | Fmaj7 | G6 | Fmaj7 | Fmaj7"

# ---- verse, two bars to a line ------------------------------------------------------------------------------------------
V_A = "E4:.5 A4:.75 A4:.25 C5:.5 A4 G4 E4:1 |"
V_B = "E4:.5 A4:.75 A4:.25 B4:.5 C5 B4 A4:1 |"
V_C = "E4:.5 A4:.75 A4:.25 C5:.5 D5 C5 A4:1 |"
V1 = (V_A + " G4:.5 A4 A4 C5 B4 A4 G4 r |" + V_B + " A4:.5 C5 A4 G4 A4 E4:1 r:.5 |"
      + V_C + " G4:.5 A4 C5 D5 C5 A4 G4 r |" + " A4:.5 C5 E5:1 D5:.5 C5:1 r:.5 | A4:.5 A4 C5 A4 G#4 B4 G#4 r |")
V1_L = "くらいいりえの よるがきらいで みんなでつなを つきにかけた ひとこえあげて あしをそろえて すこしだけ そらがきしんだ"
V1B = ("E4:.5 A4:1 C5:.5 A4 G4 E4:1 | G4:.5 A4 A4 C5 B4 A4 G4 r |" + V_B + " A4:.5 C5 A4 A4 C5 C5 A4 r |"
       + V_C + " G4:.5 A4 C5 D5 C5 A4:1 r:.5 |" + " A4:.5 C5 E5 D5 C5 D5 C5:1 | A4:.5 C5 C5 B4 G#4 B4:1 r:.5 |")
V1B_L = "かげがきえた ろじのすみまで ほんがよめると だれかわらった とおだいもりわ ひをおとして なみうちぎわで おどっていた"
V2 = ("E4:.5 A4:.75 A4:.25 C5:.5 A4 G4 A4:1 | G4:.5 A4 C5 C5 D5 C5 A4 r |" + V_B + " A4:.5 C5 A4 G4 A4 E4:1 r:.5 |"
      + V_C + " G4:.5 A4 C5 D5 C5 D5 C5 r |" + " A4:.5 C5 E5 E5 D5 C5 D5:1 | C5:.5 C5 B4 A4 G#4 B4 E5:.5 r |")
V2_L = "しおわひざまで いすわうかんで さかなのむれが まどをよぎる おしえたうたを つきがおぼえて わたしたちより じょおずにうたう"

# ---- pre-chorus ------------------------------------------------------------------------------------------------------------
P = ("A4:.5 D5:1 D5:.5 C5 A4 C5:1 | B4:.5 D5 D5 B4 D5 D5 E5 r | C5:.5 E5:1 E5:.5 D5 C5 D5:1 | C5:.5 E5 E5 D5 C5 D5 E5 r |"
     " C5:1 E5:2 r:1 | r:.5 C5 D5 C5 Ab4:1 C5:.5 D5 | C5:.5 D5 D5:1 E5 D5 | _:1 r:3 |")
LP = ("F4:.5 A4:1 A4:.5 A4 F4 A4:1 | G4:.5 B4 B4 G4 B4 B4 B4 r | A4:.5 C5:1 C5:.5 A4 A4 A4:1 | A4:.5 C5 C5 A4 A4 A4 C5 r |"
      " A4:1 C5:2 r:1 | r:.5 Ab4 Ab4 Ab4 F4:1 Ab4:.5 Ab4 | A4:.5 A4 A4:1 C5 G4 | _:1 r:3 |")
P1_L = "くつのさきが ぬれているのに だれもみんな うえをみている ああ きれいだねと いうばかり"
P2_L = "やねのうえに なみがきたのに だれもみんな つなをにぎって ああ あとすこしと いうばかり"
HEAVE, HEAVE_L = "G4:.5 G4 D5:1", "せえの"

# ---- chorus, two bars to a line ------------------------------------------------------------------------------------------------
A = "G4:.5 C5 C5:1 A4:.5 D5 D5:1 | C5:.5 E5 D5 A4 C5 D5:1 r:.5 |"               # the refrain
LA = "E4:.5 A4 A4:1 F4:.5 A4 A4:1 | G4:.5 B4 B4 E4 G4 B4:1 r:.5 |"
A2 = "G4:.5 C5 C5:1 A4:.5 D5 D5:1 | C5:.5 E5 D5 A4 D5 E5:1 r:.5 |"
LA2 = "E4:.5 A4 A4:1 F4:.5 A4 A4:1 | G4:.5 B4 B4 E4 B4 B4:1 r:.5 |"
B = "B4:.5 D5:1 D5:.5 E5 D5 B4:1 | A4:.5 C5:1 C5:.5 D5 C5 A4 r |"
LB = "G4:.5 B4:1 B4:.5 B4 B4 G4:1 | E4:.5 A4:1 A4:.5 A4 A4 E4 r |"
C = "A4:.5 C5:1 C5:.5 E5:1 D5:.5 C5 | B4:.5 D5:1 D5:.5 E5:1 D5:.5 B4 |"
LC = "F4:.5 A4:1 A4:.5 C5:1 A4:.5 A4 | G4:.5 B4:1 B4:.5 B4:1 B4:.5 G4 |"
D = "B4:.5 D5 D5 F5:1 E5:.5 B4:1 | C5:3 r:1 |"                                      # the peak falls on 手
LD = "G#4:.5 B4 B4 D5:1 B4:.5 G#4:1 | A4:3 r:1 |"
B2 = "B4:.5 D5:1 D5:.5 E5 D5 B4:1 | C#5:.5 E5:1 E5:.5 E5 D5 C#5 r |"
LB2 = "G#4:.5 B4:1 B4:.5 B4 B4 G#4:1 | A4:.5 C#5:1 C#5:.5 C#5 A4 A4 r |"
H = "A4:.5 D5 F5:1 E5:.5 D5:1.5 | r:1 G4:.5 B4 D5 D5 E5:1 | D5:1 C5:2 r:1 | r:4 |"
LH = "F4:.5 A4 D5:1 C5:.5 A4:1.5 | r:1 D4:.5 G4 B4 B4 B4:1 | A4:1 G4:2 r:1 | r:4 |"
LH1 = "F4:.5 A4 D5:1 C5:.5 A4:1.5 | r:1 D4:.5 G4 B4 B4 B4:1 | A4:1 A4:2 r:1 | r:4 |"
H2 = "A4:.5 D5 F5:1 E5:.5 D5:1.5 | r:1 G4:.5 B4 D5 E5 F5:1 | E5:1 C5:3 | _:2 r |"
LH2 = "F4:.5 A4 D5:1 C5:.5 A4:1.5 | r:1 D4:.5 G4 B4 B4 D5:1 | C5:1 G4:3 | _:2 r |"

CH, LCH = A + B + C + D + A2 + B2 + H, LA + LB + LC + LD + LA2 + LB2 + LH
CHX, LCHX = A + B + C + D + A2 + B2 + H + H2, LA + LB + LC + LD + LA2 + LB2 + LH1 + LH2
CHQ, LCHQ = A + B + C + D, LA + LB + LC + LD
REFRAIN, HOOK = "ひいて ひいて つきをひいて", "はなせない はなしたくない"
CH1_L = (REFRAIN + "おどりくるう うずのなかえ ぬれたあしを とらえるのわ だれのてだろお"
         "ひいて ひいて よるをはいで ひかりだけを だいていたい" + HOOK)
CH2_L = (REFRAIN + "そらをおおう しろいはだに のばすゆびが ふれたときに よるわもおない"
         "ひいて ひいて いきをついで しずむまちの やねをけって" + HOOK)
CHQ_L = "ひいて ひいて しおよひいて よんだこえわ あわになって このあしくび つかんでいる ああわたしのて"
CHX_L = (REFRAIN + "おどりくるう うずのそこで だれもいない あさがきても まだうたってる"
         "ひいて ひいて はなさないで ひかりだけが みちてゆくよ" + HOOK * 2)
# What the crowd joins in with: (bar, tune, words)
CROWD_1 = [(1, A, REFRAIN), (9, A2, "ひいて ひいて よるをはいで")]
CROWD_2 = [(1, A, REFRAIN), (9, A2, "ひいて ひいて いきをついで")]
CROWD_X = [(1, A, REFRAIN), (9, A2, "ひいて ひいて はなさないで")]

# ---- bridge ----------------------------------------------------------------------------------------------------------------------
BR = ("A4:1 C5:.5 D5:1.5 C5:1 | A4:1 C5:.5 D5:1.5 E5:1 | r:1 E5:.5 D5 B4 D5 B4 G4 | A4:3 r:1 |"
      " A4:.5 D5:1 D5:.5 C5 A4 C5:1 | B4:.5 D5:1 D5:.5 B4 G#4 B4 r | C5:.5 E5:1 E5:.5 D5 C5:1 r:.5 | A4:.5 C5 C5 A4 C5 D5 C5 r |"
      " A4:.5 C5 C5 E5:1 D5:.5 C5 A4 | _:2 r |"
      " A4:.5 D5 D5 D5 E5 D5 C5:1 | B4:.5 E5:1 E5:.5 D5 B4 D5 r | C5:.5 E5 E5 E5 F5 E5 C5:1 | r:.5 D5 C5:1 Ab4 C5 | _:3 r:1 | r:4 |")
BR_L1 = "このてを はなせば すむことなのに くらいよるに もどるだけで ゆびわもお つなのかたちを わすれられない"
BR_L2 = "つきわあんなに ちかくにいて わたしのかおを しらない"

WORDS = """
月曳き

[1A]
暗い入り江の 夜が嫌いで / みんなで綱を 月に掛けた
ひと声あげて 足を揃えて / 少しだけ 空が軋んだ
影が消えた 路地の隅まで / 本が読めると 誰か笑った
灯台守は 火を落として / 波打ち際で 踊っていた

[1B]
靴の先が 濡れているのに / 誰もみんな 上を見ている
ああ 綺麗だねと 言うばかり

[サビ1]
曳いて 曳いて 月を曳いて / 踊り狂う 渦の中へ
濡れた足を 捕らえるのは / 誰の手だろう
曳いて 曳いて 夜を剥いで / 光だけを 抱いていたい
離せない 離したくない

[2A]
潮は膝まで 椅子は浮かんで / 魚の群れが 窓を過る
教えた唄を 月が覚えて / 私たちより 上手に歌う

[2B]
屋根の上に 波が来たのに / 誰もみんな 綱を握って
ああ あと少しと 言うばかり

[サビ2]
曳いて 曳いて 月を曳いて / 空を覆う 白い肌に
伸ばす指が 触れたときに / 夜はもうない
曳いて 曳いて 息を継いで / 沈む町の 屋根を蹴って
離せない 離したくない

[C]
この手を離せば 済むことなのに / 暗い夜に 戻るだけで
指はもう 綱の形を / 忘れられない
月はあんなに 近くにいて / 私の顔を 知らない

[落ちサビ]
引いて 引いて 潮よ引いて / 呼んだ声は 泡になって
この足首 掴んでいる / ああ 私の手

[大サビ]
曳いて 曳いて 月を曳いて / 踊り狂う 渦の底で
誰もいない 朝が来ても / まだ歌ってる
曳いて 曳いて 離さないで / 光だけが 満ちてゆくよ
離せない 離したくない
離せない 離したくない

[アウトロ]
曳いて 曳いて 月を曳いて
"""

# ---- instrumental tunes ----------------------------------------------------------------------------------------------------------------
RIFF = [("A4:.75 B4 C5:.5 E5:.75 F5 E5:.5 | C5:.75 B4 A4:.5 E5:1.5 r:.5 | A4:.75 B4 C5:.5 F5:.75 E5 C5:.5 | B4:.75 C5 B4:.5 G#4 B4 E4:1 |"),
        ("A4:.75 B4 C5:.5 E5:.75 F5 E5:.5 | C5:.75 B4 A4:.5 E5:1.5 r:.5 | A4:.75 B4 C5:.5 F5:.75 A5 F5:.5 | E5:.75 F5 E5:.5 B4 G#4 E4:1 |")]
MOON_3 = "G5:.5 C6 C6:3 |"                                              # all it knows at first
SOLO_G = ("A4:.25 C5 D5 E5 G5:.5 E5:.25 G5 A5:.75 G5:.25 E5:.5 D5 | r:4 | F5:.5 E5:.25 D5 C5:.5 A4 D5:.25 E5 F5 A5 G5:.5 F5:.25 E5 | r:4 |"
          " E5:.25 D5 C5 A4 C5 D5 E5 G5 A5:.5 G5:.25 E5 D5 E5 G5 A5 | C6:.5 A5:.25 G5 E5 G5 A5 C6 D6:.5 C6:.25 A5 G5:.5 E5 |"
          " F5:2 E5 | C#5:3 r:1 |")
SOLO_M = ("r:4 | A5:.25 C6 D6 E6 G6:.5 E6:.25 G6 A6:.75 G6:.25 E6 D6 C6 A5 | r:4 | F6:.25 E6 D6 C6 B5 D6 C6 B5 G#5 B5 D6 F6 E6:1 |"
          " E6:.25 D6 C6 A5 C6 D6 E6 G6 A6:.5 G6:.25 E6 D6 E6 G6 A6 | C7:.5 A6:.25 G6 E6 G6 A6 C7 D7:.5 C7:.25 A6 G6:.5 E6 |"
          " B5:.25 D6 F6 A6 F6 D6 B5 A5 G#5 B5 D6 E6 G#6 E6 D6 B5 | C#6:.25 E6 G6 Bb6 G6 E6 C#6 Bb5 A5 C#6 E6 G6 Bb6:1 |")
STR_12 = ("A5:2 C6 | B5:4 | G5:2 B5 | C6:4 | A5:2 C6 | D6:3 B5:1 | B5:2 D6 | C6:2 G5 | A5:2 C6 | D6:4 | D6:2 B5 | C#6:3 E6:1 |")
STR_2 = STR_12 + " D6:2 F6 | F6:2 D6 | E6:4 | D6:2 B5 |"
STR_X = STR_12 + " D6:2 F6 | F6:2 D6 | E6:3 C6:1 | C6:2 F#6 | F6:2 D6 | D6:2 F6 | E6:4 | _:4 |"
