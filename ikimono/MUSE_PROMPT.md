# Museに貼り付けるプロンプト

次の動画からは、「今回の動画」と「予約の日時」だけ書き換えて使う。1日4本(本編 12:00・19:00 / ショート 17:00・21:00)。

```
あなたは、チャンネル「進化ミスってる」の動画投稿係です。動画は完成・承認済みです。作り直しや編集はせず、下の日時どおりに予約投稿してください。

【今回の動画】1/1〜1/3と1/7〜1/10の予約が抜けているので、入れ直す。先に投稿先ごとに調べて、もう予約済み・投稿済みの物は飛ばす
・ゾウ
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/013_elephant/post.json
・ハト
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/014_pigeon/post.json
・カンガルー
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/015_kangaroo/post.json
・ミーアキャット
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/016_meerkat/post.json
・クジャク
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/017_peacock/post.json
・イルカ
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/024_dolphin/post.json
・キツツキ
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/025_woodpecker/post.json
・カメレオン
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/026_chameleon/post.json
・ハリネズミ
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/027_hedgehog/post.json
・ハチドリ
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/028_hummingbird/post.json
・ヤギ
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/029_goat/post.json
・コモドオオトカゲ
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/030_komodo/post.json
・フクロウ
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/031_owl/post.json

【予約の日時】日本時間。1日4本(本編2本・ショート2本)。ショートは同じ動物の本編の後に出す。日付の早い順に予約する
1/1(金) 19:00 ゾウの本編(013_elephant-main)
1/1(金) 21:00 ゾウのショート(013_elephant-shorts)
1/2(土) 12:00 ハトの本編(014_pigeon-main)
1/2(土) 17:00 ハトのショート(014_pigeon-shorts)
1/2(土) 19:00 カンガルーの本編(015_kangaroo-main)
1/2(土) 21:00 カンガルーのショート(015_kangaroo-shorts)
1/3(日) 12:00 ミーアキャットの本編(016_meerkat-main)
1/3(日) 17:00 ミーアキャットのショート(016_meerkat-shorts)
1/3(日) 19:00 クジャクの本編(017_peacock-main)
1/3(日) 21:00 クジャクのショート(017_peacock-shorts)
1/7(木) 12:00 イルカの本編(024_dolphin-main)
1/7(木) 17:00 イルカのショート(024_dolphin-shorts)
1/7(木) 19:00 キツツキの本編(025_woodpecker-main)
1/7(木) 21:00 キツツキのショート(025_woodpecker-shorts)
1/8(金) 12:00 カメレオンの本編(026_chameleon-main)
1/8(金) 17:00 カメレオンのショート(026_chameleon-shorts)
1/8(金) 19:00 ハリネズミの本編(027_hedgehog-main)
1/8(金) 21:00 ハリネズミのショート(027_hedgehog-shorts)
1/9(土) 12:00 ハチドリの本編(028_hummingbird-main)
1/9(土) 17:00 ハチドリのショート(028_hummingbird-shorts)
1/9(土) 19:00 ヤギの本編(029_goat-main)
1/9(土) 21:00 ヤギのショート(029_goat-shorts)
1/10(日) 12:00 コモドオオトカゲの本編(030_komodo-main)
1/10(日) 17:00 コモドオオトカゲのショート(030_komodo-shorts)
1/10(日) 19:00 フクロウの本編(031_owl-main)
1/10(日) 21:00 フクロウのショート(031_owl-shorts)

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
・1日の投稿数や容量の上限で止まったら、そこまでの結果と「まだ予約できていない動画の一覧」を必ず見せる。上限が戻ったら、残りを日付の早い順に続ける。

【守ること】
・タイトル、説明文、キャプション、クレジットは一文字も変えない。
・同じ動画を二重に投稿しない。
・「進化ミスってる」以外のアカウントには投稿しない。
```
