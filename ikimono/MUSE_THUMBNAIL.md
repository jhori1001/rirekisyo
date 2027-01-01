# 予約済みの動画のサムネだけを差し替えるプロンプト

```
あなたは、チャンネル「進化ミスってる」の動画投稿係です。YouTubeの本編(横長)のサムネだけを、下の新しい画像に差し替えてください。

【対象】動画のタイトルと、新しいサムネのURL
・カッコウ「カッコウの子育てが人任せすぎる」
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/012_cuckoo/thumbnail_01.png
・ゾウ「ゾウの恋の季節が迷惑すぎる」
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/013_elephant/thumbnail_01.png
・ハト「ハトの巣が雑すぎる」
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/014_pigeon/thumbnail_01.png
・カンガルー「カンガルーの袋が汚すぎる」
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/015_kangaroo/thumbnail_01.png
・ミーアキャット「ミーアキャットの家族が怖すぎる」
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/016_meerkat/thumbnail_01.png
・クジャク「クジャクのナンパがズルすぎる」
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/017_peacock/thumbnail_01.png
・ライオン「ライオンのオスが働かなすぎる」
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/018_lion/thumbnail_01.png
・ダチョウ「ダチョウの頭が悪すぎる」
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/019_ostrich/thumbnail_01.png
・ラクダ「ラクダの口説き方がキモすぎる」
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/020_camel/thumbnail_01.png
・リス「リスが疑り深すぎる」
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/021_squirrel/thumbnail_01.png
・ペリカン「ペリカンが何でも飲み込みすぎる」
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/022_pelican/thumbnail_01.png
・カラス「カラスが根に持ちすぎる」
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/023_crow/thumbnail_01.png
・イルカ「イルカの性格が悪すぎる」
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/024_dolphin/thumbnail_01.png
・キツツキ「キツツキのドングリ集めが異常すぎる」
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/025_woodpecker/thumbnail_01.png
・カメレオン「カメレオンが隠れる気なさすぎる」
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/026_chameleon/thumbnail_01.png
・ハリネズミ「ハリネズミがツバまみれすぎる」
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/027_hedgehog/thumbnail_01.png
・ハチドリ「ハチドリの燃費が悪すぎる」
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/028_hummingbird/thumbnail_01.png
・ヤギ「ヤギのモテ方が臭すぎる」
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/029_goat/thumbnail_01.png
・コモドオオトカゲ「コモドオオトカゲの食事が汚すぎる」
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/030_komodo/thumbnail_01.png
・フクロウ「フクロウの賢さが見かけ倒しすぎる」
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/031_owl/thumbnail_01.png
・ウサギ「ウサギの食べ物がひどすぎる」
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/032_rabbit/thumbnail_01.png
・パンダ「パンダの食生活が間違いすぎる」
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/033_panda/thumbnail_01.png
・チーター「チーターの根性がなさすぎる」
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/034_cheetah/thumbnail_01.png
・サイ「サイの突進が雑すぎる」
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/035_rhino/thumbnail_01.png
・ワニ「ワニの口が不器用すぎる」
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/036_crocodile/thumbnail_01.png
・キツネ「キツネのおしっこが多すぎる」
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/037_fox/thumbnail_01.png

【手順】
1. YouTubeで、タイトルが同じ本編を探す(予約済み・公開済みの両方)。見つかった動画だけを対象にする。
2. 画像をダウンロードして、その動画のサムネに設定する。
3. 見つからない動画は、新しく投稿せず「見つからない」と表に書く。
4. 最後に「動画・差し替えできたか・公開予定日時」を表で見せる。できない時は、出たエラー文をそのまま見せる。

【守ること】
・変えるのはサムネだけ。タイトル、説明文、公開日時、公開設定は触らない。
・動画の上げ直しや削除をしない。
・ショート、Instagram、TikTokは触らない。
・「進化ミスってる」以外のアカウントは触らない。
```
