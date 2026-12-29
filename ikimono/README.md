# 進化ミスってる — 動画自動制作システム

生き物の意味不明な生態を、無駄に真面目に解説する動画を、企画から投稿待機まで作ります。

## 準備（Linux / Docker）
```
python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt
docker run -d -p 127.0.0.1:50021:50021 voicevox/voicevox_engine:cpu-ubuntu24.04-latest
```
ほかに ffmpeg、Node.js と Playwright(Chromium)、台本AI用の `claude` コマンド（Claude Code）を使います。
Playwright の場所が違う環境では `factory/graphics.js` の require を直してください。

## 毎日の使い方
```
python run.py new タコ "Octopus vulgaris" "タコの脱走能力が異常すぎる" "狭い隙間を抜ける"
python run.py run 002_octopus        # 失敗しても、同じコマンドで止まった工程から再開
python run.py run 002_octopus --from main   # 途中の工程からやり直す
python dashboard.py                  # 管理画面 http://127.0.0.1:8080
```
自動: 重複確認 → 調査 → 台本 → 別セッションのAI審査(最大3稿) → 出典照合 → 音声 → 素材候補の収集 → レンダリング → サムネイル → 概要欄 → 品質検査。

人の判断で止まる所:
1. **素材選び**: `candidates.json` の写真を目視し、`shots.json`（カット割り）と `meta.json` の `thumbnails` を作る。001 が見本。死んだ個体や種の誤認を機械だけでは防げないため。
2. **台本が3稿とも90点未満**: 台本を直すか、納得なら再実行して先へ進める。
3. **完成の承認**: 全編を視聴して管理画面で承認。YouTubeへの公開機能は意図的に付けていない。

## 主なファイル
| 場所 | 役割 |
|---|---|
| `planning/ideas.tsv` `planning/top10.md` | 企画100案と上位10案 |
| `planning/style_guide.md` | 台本の規則（AIにも渡る） |
| `projects/<ID>/script.json` `shots.json` | 台本 / カット割り。直して再実行すれば反映 |
| `factory/graphics.html` | 図解アニメ。関数を1つ足すと使える |
| `factory/audio.py` | BGM・効果音の合成 |
| `library/assets.json` | 素材の出典・許諾。実体は自動で再取得 |
| `output/<ID>/` | 完成ファイル一式 |

## 権利
- 音声: `VOICEVOX:青山龍星` の表記が必須。**個人利用が前提**で、企業が関わる場合は「ななはぴ」への事前確認が必要。`config.json` で変更可（例: 玄野武宏 = 11）。
- 写真は CC0 / CC BY だけを採用し、画面と概要欄に表記。NC・ND・SA は自動で除外。
- 収益化を保証するものではありません。

## 好きなBGMを使う
配布サイトから正規に入手した曲を `library/bgm/` に置き、`config.json`（全動画）か各 `meta.json`（1本だけ）に書きます。出典と規約の記載がない曲では止まります。
```json
"bgm": {"file":"曲.mp3","title":"曲名","author":"作者","source_url":"配布ページ","terms_url":"利用規約","start":0}
```
曲ファイルは単体配布が禁止のものが多いためGitには入りません（別の環境では置き直してください）。`start` は使い始める秒数。外部BGMを使うと、ショートは自作BGM版 `shorts_original_bgm.mp4` も書き出します。
ループ、緊張場面でこもらせる処理、オチ前の無音、声との音量調整は自動です。他人の動画から抜き出した音は使わないでください。

## 投稿(Muse連携)
`package` 工程が `output/<ID>/post.json` を作ります。`python run.py approve <ID>`(または管理画面の承認)を実行するまで `ready` は false で、Museへの指示書 `MUSE.md` は投稿を禁じています。承認後はコミットとプッシュが必要です。
