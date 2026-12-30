# 引き継ぎ書(別のPC・別のClaude Code用)

1台目のClaude Codeが12題材を作りながら、チャンネル主の指摘で固めたやり方。**この通りに作れば同じ品質になる。** 作業前に、この文書・`planning/style_guide.md`・`planning/goi.md` を全部読む。

## 1. 2台で作る時の決まり
- 2台目は `gaming-pc` ブランチだけに保存する。`claude/elegant-pascal-mqnyvw`(1台目)と `main` には書き込まない。
- 題材は `planning/ideas.tsv` の**行番号が偶数のものが2台目、奇数が1台目**。着手前に `git fetch origin` し、`git ls-tree --name-only origin/claude/elegant-pascal-mqnyvw ikimono/projects/` で、同じ動物が作られていないか確かめる(過去の題材は使わない)。
- 番号は2台目が101番から。`config.local.json`(Gitに入らない)を作る:
```json
{"id_start":101,"publish_base":"https://raw.githubusercontent.com/jhori1001/rirekisyo/gaming-pc/ikimono/output"}
```
- 悪口と落とし方は、**両方のPCの直近2本**とかぶらせない(1台目の台本は `git show origin/claude/elegant-pascal-mqnyvw:ikimono/projects/<ID>/script.py`)。

## 2. 準備(Windows は WSL2 の Ubuntu の中で作業する)
リポジトリは `/mnt/c` ではなく WSL のホームに置く(遅さと文字化けを避けるため)。
```
sudo apt install -y ffmpeg git python3-venv fonts-noto-cjk
cd ikimono && python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt
npm install playwright && npx playwright install --with-deps chromium      # Node.js 20以上
docker run -d --name vv -p 127.0.0.1:50021:50021 voicevox/voicevox_engine:cpu-ubuntu24.04-latest
curl -s 127.0.0.1:50021/version
```
- 声は VOICEVOX 青山龍星(speaker 13)。画質・声・音量の設定(`config.json`、`factory/render.py`)は変えない。GPU書き出しに替えると画質が変わるので、チャンネル主に聞くまで使わない。
- チャンネル主に手で置いてもらうもの(再配布禁止。Gitに入れない): `library/bgm/Shake.mp3`(YouTubeオーディオライブラリの Shake / Anno Domini Beats)、`library/sfx/impact.mp3`(効果音ラボの衝撃音)。**2つとも1台目と同じファイル**を使う。別の曲や合成音で代用しない。
- PixabayのAPIキーは `~/.ikv_pixabay_key` に置く。**チャット・ログ・Gitに出さない。** キー入りのURLも保存しない。

### 準備ができたかの確認
```
tools/render.sh 008_giraffe     # 素材は自動で取り直される。work/render_008_giraffe.log を見る
```
ログに「package 完了」があり、「38 38」、main が約102秒、最後が LOOK なら成功。**「失敗」と出た時の「38 38」は前回の古い結果なので信じない。**
`work/look/` の画像を開き、保存済みの `output/008_giraffe/` の動画と見比べる。終わったら `git checkout -- output projects library` で元に戻す(確認用なので保存しない)。

## 3. 1本の作り方(本編とショートで1題材)
1. **題材**: `python run.py new キツネ "Vulpes vulpes" "キツネの〜が〜すぎる" "ひとこと"` → 表示されたIDのフォルダができる。題は聞いて一発で分かる言葉にする。
2. **調べる**: Web検索で、大学・論文・動物園・博物館を優先。衝撃的な話は出典2つ以上。`references.json` は `{"短いID":{"title","url","publisher","facts":[],"confidence","checked"}}`。本文を読めず抜粋だけで確認したなら、そう書く。
3. **台本**: `projects/<ID>/script.py`。見本は `projects/008_giraffe/script.py` と `projects/012_cuckoo/script.py`(行の並びと役割を写し、中身は全部新しくする)。まとめて書く時の道具は `tools/examples/scripts_008-012.py`。直したら `python run.py build-script <ID>`。
   - `text` は字幕(`/`改行 `*黄*` `!赤!`)、`read` は声。**両方を必ずそろえる**。片方だけ直すと字幕と声がずれる。
4. **写真**: `tools/photos.py` で search → 一覧を目で見て選ぶ → fetch → 拡大して確認 → add。
5. **動く映像**: `tools/pixabay.py` で search → fetch → 中身を目で確認 → add。その動物がなければ他の動物で代用し、左上に「映像：コウノトリ」の札を付ける。目安は本編の3〜6割。
6. **カット割り** `shots.json` と `meta.json`: 見本は `tools/examples/shots_008-012.py`(写真・図解・判子・特大テロップ)、`tools/examples/video_009-012.py`(動く映像への差し替えと札)。`plan.json` も同じ所で作る。
7. **審査と尺**: `python tools/review.py <ID>` を `FATAL []` になるまで直してくり返す(台本・shots・meta を直したら必ずやり直す)。`python tools/timeline.py <ID>` で、本編90〜120秒、ショート40秒未満、各カット0.9〜4.6秒、読み間違いがないかを見る。
8. **書き出し**: `tools/render.sh <ID>`(1本4〜7分。`work/render_<ID>.log` の最後が LOOK で成功、「失敗」なら途中で止まっている。同時に2本まで)。
9. **目視**: `work/look/<ID>_main.jpg`、`_shorts.jpg`、`_th.jpg` を開き、**全カットを自分の目で見る**。直したら8へ戻る。
10. **見せる**: 動画をチャンネル主に見せて待つ。**「承認」と言われるまで承認も投稿もしない。** 承認されたら `python run.py approve <ID>` → コミット → `gaming-pc` にプッシュ → `MUSE_PROMPT.md` の「今回の動画」と「予約の日時」を替えて(2台合わせて1日に本編2本・ショート2本。本編 12:00・19:00、ショート 17:00・21:00。ショートは同じ動物の本編の後に出し、関連動画に本編を設定する。空いている日時をチャンネル主に確認)、全文をチャットに出す。

## 4. 目視で必ず見る所(実際に失敗したもの)
- 最初の画面(=サムネ): 題の文言+何の動物か分かる顔のドアップ。文字は下、目と顔にかぶせない。
- 判子・札・特大テロップが目や顔を隠していないか、画面の端で切れていないか。
- ショートで主役が左右に切れていないか(`focus` で直す。縦は横幅の3割しか映らない)。
- 最後の「○○です」で顔が見えているか。顔を伏せたカットは使わない。
- 言葉と映像が合っているか(「鮮やかなピンク」で白い個体、巣の話に巣を作らない種、は不可)。
- 図解が文字だけになっていないか。動物の絵が動く専用アニメを `factory/scenes.js` に毎回描く(`num`などの文字カードはQCで不合格)。
- 図解の文字のはみ出し、文字やロゴ入りの写真、死んだ個体、種の間違い、AI生成っぽい素材。
- 写真1枚は1本で3回まで。サムネの写真は動画の中にも1カット残す。

## 5. チャンネル主の好み(同じ指摘をさせない)
- 「まず特徴、次に長所、そこから短所で一気にバカにする」。口は悪く、語尾は丁寧。遠回しの分析ではなく直球の悪口。ただし「ゴミ・クズ・カス」は言い過ぎなので使わない。
- 「アホ」の使い回しは禁止(1本で0〜1回)。意味の分からない言い回しや、題名と関係ない豆知識は入れない。
- 最初は声だけ、2文目から音楽。音楽は最後まで止めない。曲は全部 Shake、効果音は衝撃音だけ。
- 「死」は画面にも概要欄にも出さない(自動で◯になる)。毛玉=けだま、木の実=きのみ(「このみ」は✕)、気色=きしょく。
- 概要欄に参考文献と使用素材を書かない(VOICEVOX・BGM・写真の1行だけは必要なので自動で入る)。
- バナー・アイコンは作らない。
- 報告は短く、分かりやすい日本語で。できなかったこと、確かめていないこと(音は聴けない等)は正直に書く。
- 自分で判断できることは聞かずに進める。

## 6. 守ること
- 他のYouTuberの映像・台詞・決め台詞・音源は使わない。特定の実在ナレーターの声をまねない。
- 素材は CC0 / CC BY / Pixabay だけ。取得制限(429など)は回避せず、待つか別の素材にする。
- 有料のAPIを勝手に使わない。個人情報を外部に送らない。リポジトリは公開されている。
- AIの点数だけで完成にしない。検査38項目、審査 FATAL なし、全カット目視の3つがそろって「確認待ち」。
