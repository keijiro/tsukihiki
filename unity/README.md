# 月曳き — リリックビデオ

[21 枚の原画](Assets/Plates)を使った 28 カットの作品です。
暗い海と明け方の岩礁、月に結んだ朱の綱と水中でほどける繊維を対にしました。
[カット一覧](Docs/Scenes.jpg) · [原画の生成プロンプト](Docs/Prompts.md)

## プレビュー

Unity 6000.7.1f1 でこの `unity/` フォルダを開き、
[Assets/Main.unity](Assets/Main.unity) の **Music Video** を選択します。
Film の **Preview** を動かすと、編集モードで指定した秒数の画面を確認できます。
Play で同梱の [MP3](Assets/Film/tsukihiki.mp3) が冒頭から再生されます。

| キー | 操作 |
| --- | --- |
| Space | 一時停止・再開、曲が終了したときは先頭から再生 |
| ← / → | 5 秒戻る・進む |
| Home | 先頭に戻る |

## MP4 の書き出し

1. [楽曲の書き出し](../studio/README.md#書き出し)で歌入りの `studio/dist/tsukihiki.wav` を用意します。音源に変更がなければ既存の WAV をそのまま使えます。
2. FFmpeg を用意します。libx264 と AAC が必要です。macOS では `/opt/homebrew/bin/ffmpeg` を優先し、ほかの環境では PATH を参照します。
3. Unity で `Assets/Main.unity` を開き、編集モードで **Film → Export MP4** を選びます。保存先の初期値は `Recordings/tsukihiki.mp4` です。

[Export.cs](Assets/Film/Editor/Export.cs) は WAV のサンプル数からフレーム数を決め、
1920 × 1080、30 fps の H.264 と 48 kHz、320 kbps の AAC にエンコードします。

## 映像と文字の編集

- [Storyboard.cs](Assets/Film/Storyboard.cs) でカットの開始秒、文字の中心と組み方向、カメラの寄り引き、水面の高さ、飛沫、水中の光を調整します。原画を追加する場合は Music Video の **Plates** にも登録します。
- [Tide.shader](Assets/Film/Tide.shader) が波の反射、渦、飛沫、気泡、朱の綱を走る光と、波紋の形に広がる場面転換を描きます。
- [Lyrics.txt](Assets/Film/Lyrics.txt) は 1 行が 1 画面で、各語の前の数値が表示時刻（秒）、`/` が改行、時刻だけの行が消去の合図です。[Lettering.cs](Assets/Film/Lettering.cs) で文字の大きさや出入りを調整します。

歌詞や譜面を変えたら楽曲を書き出し、`studio/` で `uv run python lyrics.py` を実行します。
[lyrics.py](../studio/lyrics.py) は主旋律と掛け声の MIDI 歌詞イベントに
`marks.json` の冒頭の余白（現在 0.600 秒）を加え、漢字表記を割り当てます。
語の長さや改ページの位置を変えたときはスクリプト内のモーラ数を、構成を変えたときはカットや終盤の演出時刻も見直してください。

文字を追加したら macOS で `unity/` から `swift Tools/Typeset.swift` を実行し、
シーンを開き直します。ヒラギノ明朝と Baskerville から文字画像と索引を生成します。
プレビューと書き出しには生成済みの画像を使います。

## プレビュー用 MP3 の更新

楽曲の変更を Unity での再生にも反映するときは、`unity/` から次を実行します。
歌声のクレジットは Studio の MP3 から引き継ぎます。

```sh
song=../studio/dist/tsukihiki
ffmpeg -i "$song.wav" -i "$song.mp3" -map 0:a -map_metadata 1 \
  -c:a libmp3lame -b:a 256k -id3v2_version 3 Assets/Film/tsukihiki.mp3
```

曲の長さやエンコーダーを変えた場合は、[Film.cs](Assets/Film/Film.cs) の
Preview の範囲と、MP3 の先頭・末尾の余白補正も確認してください。
