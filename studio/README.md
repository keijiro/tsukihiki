# 月曳き

オルタナティブロック寄りの J-POP。譜面は Python で書き、[agentic-music-studio](https://github.com/keijiro/agentic-music-studio) で演奏、歌唱、ミックスしています。
作詞・作曲・編曲は Claude Opus 5.6 です。公開するときは、次の歌声のクレジットを必ず添えてください。

> VOICEVOX:四国めたん、VOICEVOX:春日部つむぎ、VOICEVOX:雨晴はう、VOICEVOX:九州そら

## 書き出し

以下はすべてこの `studio/` フォルダで実行します。初回は uv、Node.js、FFmpeg を用意し、
[agentic-music-studio のセットアップ](https://github.com/keijiro/agentic-music-studio#セットアップ)に従って
GeneralUser GS と VOICEVOX を `~/.local/share/agentic-music-studio/` に配置してください。

```sh
uv sync --locked
uv run python -m studio.build songs/tsukihiki            # dist/ に歌入りとオフボーカルの WAV・MP3、MIDI
uv run python -m studio.build songs/tsukihiki --check    # 譜面の検査とピアノロールだけ
```

歌入りの `dist/tsukihiki.wav` は [Unity での MP4 書き出し](../unity/README.md#mp4-の書き出し)にも使います。
歌詞やタイミングを変えた場合は、楽曲の書き出し後に `uv run python lyrics.py` で
[映像用の歌詞](../unity/Assets/Film/Lyrics.txt)を更新します。

歌声の推論結果は毎回わずかに変わります。今のテイクを残すには `build/voice/` を消さないでください。
MIDI は演奏データです。打楽器や「月」の合成音、歌声、アンプやミックスの処理は WAV と MP3 で聴けます。

## 構成

134 BPM、4/4。サビのたびに調が上がります（変ロ → ロ → 変ニ長調）。

| 時間 | 区間 | 内容 |
| --- | --- | --- |
| 0:00 | イントロ | 掛け声と太鼓、遠い「月」の 3 音。続いて三味線とギターのリフ |
| 0:22 | 1A | マリンバ、ベース、コンガ。後半から四つ打ち |
| 0:50 | 1B | ハーフテンポ。「せーの」でサビへ |
| 1:05 | サビ1 | 変ロ長調 |
| 1:33 | 間奏 | リフ。ここで半音上がる |
| 1:40 | 2A, 2B | FM ベース。「月」が歌の語尾を真似る |
| 2:09 | サビ2 | ロ長調。シンセのスタブと弦が加わる |
| 2:38 | ソロ | ギターのフレーズを「月」が弾き返す |
| 2:52 | C メロ | 水の中。「知らない」の語尾がささやきに変わる |
| 3:21 | 落ちサビ | 「引いて 引いて 潮よ引いて」。逆再生した残響から一人の「せーの」へ |
| 3:39 | 大サビ | 変ニ長調。最後の「離したくない」で伴奏を引き、「な」で全員が戻る |
| 4:14 | アウトロ | 声が一人ずつ減り、「月」だけが残る |

## ファイル

- `songs/tsukihiki/material.py`: 旋律、歌詞、コード進行。編曲より先にここを直します。歌詞の漢字表記は末尾の `WORDS` にあります
- `songs/tsukihiki/blocks.py`: 繰り返し出てくるリフ、B メロ、サビの伴奏
- `songs/tsukihiki/band.py`: 音色とミックスの初期値、コードを演奏パターンにする関数。`near` が「月」の近さです
- `songs/tsukihiki/sound.py`: 打楽器、ベース、マリンバ、「月」の合成、ギターアンプとミックスバスの処理。`LAYERS` は合成音に対するサンプル音の RMS 比です
- `songs/tsukihiki/vocal.py`: 発音のタイミング、抑揚、声質、エフェクト。`tune()` の変更時は全声部なら `TAKE`、主旋律だけなら `LEAD_TAKE`、近接した歌い方だけなら `CLOSE_TAKE` を更新します
- そのほかの `songs/tsukihiki/*.py`: 区間ごとの編曲
