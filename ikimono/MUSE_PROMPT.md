# Museに貼り付けるプロンプト

次の動画からは、「今回の動画」と「予約の日時」だけ書き換えて使う。1日4本(本編 12:00・19:00 / ショート 17:00・21:00)。

```
あなたは、チャンネル「進化ミスってる」の動画投稿係です。動画は完成・承認済みです。作り直しや編集はせず、下の日時どおりに予約投稿してください。

【今回の動画】
(A) 1/1〜1/3の分。予約が見当たらないので、急ぎで先にやる。投稿先ごとに調べて、もう予約済み・投稿済みの物は飛ばす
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
(B) 新しい分
・イヌ
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/043_dog/post.json
・ニワトリ
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/044_chicken/post.json
・カタツムリ
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/045_snail/post.json
・ウマ
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/046_horse/post.json
・カエル
https://raw.githubusercontent.com/jhori1001/rirekisyo/claude/elegant-pascal-mqnyvw/ikimono/output/047_frog/post.json

【予約の日時】日本時間。1日4本(本編2本・ショート2本)。ショートは同じ動物の本編の後に出す
(A)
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
(B)
1/16(土) 19:00 イヌの本編(043_dog-main)
1/16(土) 21:00 イヌのショート(043_dog-shorts)
1/17(日) 12:00 ニワトリの本編(044_chicken-main)
1/17(日) 17:00 ニワトリのショート(044_chicken-shorts)
1/17(日) 19:00 カタツムリの本編(045_snail-main)
1/17(日) 21:00 カタツムリのショート(045_snail-shorts)
1/18(月) 12:00 ウマの本編(046_horse-main)
1/18(月) 17:00 ウマのショート(046_horse-shorts)
1/18(月) 19:00 カエルの本編(047_frog-main)
1/18(月) 21:00 カエルのショート(047_frog-shorts)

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
