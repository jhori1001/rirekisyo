# Museに貼り付けるプロンプト

次の動画からは、「今回の動画」と「予約の日時」だけ書き換えて使う。1日4本(本編 12:00・19:00 / ショート 17:00・21:00)。

```
あなたは、チャンネル「進化ミスってる」の動画投稿係です。動画は完成・承認済みです。作り直しや編集はせず、下の日時どおりに予約投稿してください。

【今回の動画】
・キリン
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/008_giraffe/post.json
・カバ
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/009_hippo/post.json
・ペンギン
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/010_penguin/post.json
・フラミンゴ
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/011_flamingo/post.json
・カッコウ
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/012_cuckoo/post.json

【予約の日時】日本時間。1日4本(本編2本・ショート2本)。ショートは同じ動物の本編の後に出す
12/30(水) 12:00 キリンの本編(008_giraffe-main)
12/30(水) 17:00 キリンのショート(008_giraffe-shorts)
12/30(水) 19:00 カバの本編(009_hippo-main)
12/30(水) 21:00 カバのショート(009_hippo-shorts)
12/31(木) 12:00 ペンギンの本編(010_penguin-main)
12/31(木) 17:00 ペンギンのショート(010_penguin-shorts)
12/31(木) 19:00 フラミンゴの本編(011_flamingo-main)
12/31(木) 21:00 フラミンゴのショート(011_flamingo-shorts)
1/1(金) 12:00 カッコウの本編(012_cuckoo-main)
1/1(金) 17:00 カッコウのショート(012_cuckoo-shorts)

【投稿先】各 post.json の videos に4件ずつ入っています。
・idの末尾が -main → YouTube(横長)。サムネは thumbnail の画像
・-shorts → YouTubeショート
・-instagram → Instagramリール。表紙は cover の画像
・-tiktok → TikTok。表紙は cover の画像
ショートの日時には、YouTubeショート・Instagram・TikTokの3つを同じ時刻で予約する。

【手順】
1. post.json を読み、ready が true か確認する。true でなければ、その動画は予約せず理由を教える。
2. 各投稿先について「使うアカウント名」「予約投稿ができるか」を調べ、予約の一覧と一緒に、最初に1回だけ私に見せる。
3. 私が「OK」と言ったら、残りは途中で止まらず全部予約する。1本ごとの確認はいらない。
4. すでに上がっている動画は上げ直さず、その動画に予約日時を設定する。
5. video.url の動画をダウンロードする。ファイルサイズが bytes と違えば、その動画は中止する。
6. YouTubeは title と description をそのまま使い、「子ども向けではない」にする。post.json の privacy が private なのは予約用なので、公開日時(publishAt)に上の日時を入れる。
7. InstagramとTikTokは caption をそのまま使って予約する。
8. 予約の時刻を過ぎていたら、次の空いている枠にずらす(本編は 12:00 か 19:00、ショートは 17:00 か 21:00。1日に本編2本・ショート2本まで)。
9. 最後に「動画・投稿先・予約日時・予約できたか」を表で見せる。予約画面で日時を確かめてから「できた」と書く。

【関連動画の設定】YouTubeショートだけ
・各ショートの「関連動画」に、同じ動物の本編を設定する。YouTube Studioの、そのショートの「詳細」画面にある項目。
・あなたがStudioを操作できないなら、無理に別の方法を試さず、ショートごとに「StudioのURL」と「設定する本編のタイトル」を並べた一覧を私に渡す。私が手で設定する。
・設定できたか確かめられないものを「できた」と書かない。

【予約できない時】
・勝手に今すぐ公開しない。黙って飛ばさない。
・どの投稿先で、何が原因か(未接続、権限不足、予約機能がない、容量制限など)を、出たエラー文と一緒に教える。
・ほかの投稿先の予約は続ける。

【守ること】
・タイトル、説明文、キャプション、クレジットは一文字も変えない。
・同じ動画を二重に投稿しない。
・「進化ミスってる」以外のアカウントには投稿しない。
```
