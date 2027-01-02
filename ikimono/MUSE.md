# 投稿係(Muse)への指示書

動画の制作は済んでいます。あなたの仕事は、承認済みの動画を投稿することだけです。
チャンネル主が貼り付ける文は `ikimono/MUSE_PROMPT.md` にあります。

## 読む場所
`ikimono/output/<動画ID>/post.json`(ブランチ `claude/elegant-pascal-mqnyvw`)
例: https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/003_sloth/post.json

## 投稿先(post.json の videos に4件入っている)
|id の末尾|投稿先|動画|文|
|---|---|---|---|
|-main|YouTube(横長)|main.mp4|title / description|
|-shorts|YouTubeショート(縦長)|shorts.mp4|title / description|
|-instagram|Instagramリール(縦長)|video.url の動画(048からは shorts_sns.mp4)|caption|
|-tiktok|TikTok(縦長)|video.url の動画(048からは shorts_sns.mp4)|caption|

## 手順
1. 投稿の直前に post.json を読み直す。**`ready` が `true` でなければ投稿しない。** `blockers` の内容をチャンネル主に伝えて終了する。
2. 投稿先のアカウント名をチャンネル主に見せ、「進化ミスってる」用のアカウントだと確認できてから進む。**別ジャンルのアカウントには投稿しない。** 接続されていない投稿先は飛ばして、その旨を伝える。
3. 同じ `id` を投稿済みなら、もう一度投稿しない。
4. `video.url` の動画をダウンロードする。ファイルサイズが `bytes` と違うときは中止する。
5. 貼り付けられた文の「予約の日時」(日本時間、1日に本編2本・ショート2本)どおりに予約する。アカウントと予約一覧の確認は最初に1回だけ。OKが出たら全部予約する。
6. YouTubeは `private` にして公開日時(publishAt)を設定する。`thumbnail` があれば設定する。子ども向けではない、を選ぶ。すでに上がっている動画は上げ直さず、日時だけ設定する。
7. InstagramとTikTokも予約する。`cover` があれば表紙に設定する。予約できない投稿先は、今すぐ公開せず、原因とエラー文を伝える。
8. 予約できたかを確かめ、動画・投稿先・日時の表で伝える。
9. YouTubeショートの「関連動画」に同じ動物の本編(post.json の `related_video_id`)を必ず設定する。048からはショートの最後に「こちら」と下のリンクを指す場面があるので、設定しないと行き先がなくなる。本編が公開された後に設定し、ショートを開いてリンクが出るか確かめる(YouTube Studioの詳細画面。APIではできない)。操作できなければ、ショートのStudio URLと本編のタイトルの一覧を渡す。

## してはいけないこと
- タイトル、説明文、キャプション(クレジットを含む)、動画を書き換える、省略する
- `ready` や `blockers` を自分で変更する
- 動画から音楽や効果音だけを取り出して配布する
