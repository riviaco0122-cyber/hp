# -*- coding: utf-8 -*-
# build.py の一部：WEB集客支援・WEB採用支援のページの、文字を減らした型（人の指摘 2026-12-24「1スクロールの中に死ぬほど文字が詰まってるように見える」）。単独では動かない。
#
# 決まり（docs/service-pages/scoring.md 1-3b）
#   ・1画面で言うことは1つ。見出しと数字と絵を大きく、説明は1〜2行。1画面の平均は PC 260字・スマホ200字まで
#   ・詳しい条件・細かい作業は開く欄（more）へ。料金・別にかかるもの・1か月・1週間前・税別は、開かなくても見える所に置く
# WEB_SHORT にキーがあるページだけ、この型で組む。見た目は css/service.css（このページだけで読む）。

# 「〜」のつく料金の意味（人の確認 2026-12-25。docs/service-pages/briefs.md 7章）
FROM_ONE = "基本の内容の料金です。<wbr><n-b>ほかに足したいことがあれば、</n-b><wbr><n-b>別にお見積もりします。</n-b>"  # 詳しいページ用
SV_TERMS = "税別｜1か月から｜解約は1週間前まで"

# secs＝冒頭のあとの節の並び（SV_SECS の名前）。fee_at＝冒頭で料金の札を絵のどの角に重ねるか（rt・lb・rb）。works＝当社がすること（言葉, 絵。絵は web_pics.py の sv_pic の名前）。ask_after＝（どの節のあとに相談のボタンを足すか, 添える言葉）。pains＝冒頭のすぐ下に置く、悩みと当社がすること（悩み, すること。悩みは docs/service-pages/briefs.md 4章の仮の言葉なので、お客様の声のように見せない）。works＝料金に含む作業。next＝相談のあとに当社がすること（最後の相談の帯に出す）。note＝料金のすぐ下に、開かなくても見える形で置く条件
WEB_SHORT = {
    "search-ads": dict(
        fee_at="lb",
        pain_title="クリックは増えたのに、|問い合わせが|来ないとき", pain_lead="広告が悪いとは限りません。出す言葉、広告文、開いたページのどれかが、ずれています。",
        pains=[("クリックはあるのに、|問い合わせがない", "依頼と関係のない検索にも、広告が出ている", "実際に検索された言葉を見て、出さない言葉を足します"),
               ("広告を開いて、|すぐ離れてしまう", "広告で言ったことが、開いたページに書かれていない", "広告文と、ページの最初の言葉を合わせます"),
               ("効いているか、|判断できない", "電話やLINEで来た問い合わせを、数えていない", "問い合わせを数え、1件あたりの費用でお伝えします")],
        lead="検索広告は、見せる相手を広げるほど、頼む気のない人のクリックにも費用がかかります。出す言葉と出さない言葉を決め、問い合わせ1件にいくらかかったかを見て、毎月直します。",
        secs=["words", "case", "numbers", "vs"],
        case_title="「半信半疑」から、|月平均9件の|見積もり依頼へ。",
        works=[("言葉を選ぶ", "o-lens"), ("広告文を書く", "o-note"), ("地域と予算を|決める", "o-pin"), ("毎月、|報告して直す", "o-letter")],
        vs_title="急ぐなら検索広告、|長く続けるならSEO。",
        note="広告費は、Googleなどに支払う実費です。広告から開くページの制作は、別に見積もりをお出しします。",
        steps=[("you", "相談"), ("we", "計画と|見積もり"), ("you", "広告文の|確認"), ("we", "配信・|見直し")],
        term="始めるまでの期間は、お見積もりのときにお伝えします。",
        next="お仕事と地域を伺い、広告費の目安をお伝えします。ほかの方法が合うときは、そうお伝えします。",
    ),
    "website": dict(
        fee_at="rt",
        pain_title="きれいにしても、|問い合わせが|増えないとき", pain_lead="足りないのは、デザインではなく、頼む人が知りたいことかもしれません。",
        pains=[("見られているのに、|問い合わせがない", "会社の言いたいことが並び、料金や頼み方が分からない", "頼む人が確かめる順に、範囲、料金の目安、流れを載せます"),
               ("ほかの会社と、|同じに見える", "「丁寧」「安心」など、どこでも言える言葉で書いている", "選ばれている理由を伺い、仕事の事実で違いを書きます"),
               ("公開したまま、|古くなっていく", "誰が、いつ直すかが決まっていない", "送っていただいた文章や写真を、月1回、当社で差し替えます")],
        lead="紹介された人も、検索した人も、頼む前にホームページで確かめます。見た目を新しくする前に、何が不安で、何が決め手になるかを考え、載せることと順番を決めます。",
        ask_after=("price", "プランは、|あとから変えられます。"),
        secs=["pages", "case", "own"],
        case_title="毎月数件だった|直接の問い合わせが、|10数件に|なりました。",
        steps=[("you", "相談"), ("we", "無料の|見本"), ("you", "見本を見て|決める"), ("we", "制作・|公開")],
        next="会社のことを伺い、無料の見本をつくります。頼むかどうかは、見てから決められます。",
    ),
    "map": dict(
        fee_at="lb",
        pain_title="地図に出ているのに、|来てもらえないとき", pain_lead="地図で見つけたお客様は、口コミや写真を見て、行くかどうかを決めています。",
        pains=[("近くで検索しても、|店が出てこない", "業種やサービスの登録が、探す人の言葉と合っていない", "業種、サービス、説明文を、お客様の言葉で書き直します"),
               ("見られているのに、|来店が増えない", "店内、料金、駐車場など、決める材料が足りない", "来る前の不安が消える写真を、10枚ほど選びます"),
               ("厳しい口コミが、|そのままに|なっている", "返信がなく、読んだ人には店の考えが分からない", "次に読む人に向けて、返信文の下書きをつくります")],
        lead="地図で上に出ても、営業時間が違う、店の中が分からない、では選ばれません。見つけてもらうことと、選んでもらうこと。その両方を整えます。",
        ask_after=("look", ""),
        secs=["rank", "look", "reply"],
        price_title="はじめの設定と、|毎月の運用の料金",
        note="別にかかるもの：写真の撮影、2店舗目から。",
        steps=[("you", "相談"), ("we", "今の情報の|確認"), ("you", "本人確認と|写真"), ("we", "初期設定・|運用")],
        term="初期設定が終わるまでの期間は、お見積もりのときにお伝えします。",
        next="お店の名前で今の表示を見て、直す所をお伝えします。頼むかどうかは、聞いてから決められます。",
    ),
    "seo": dict(
        fee_at="rt",
        pain_title="記事を書いても、|仕事に|つながらないとき", pain_lead="原因は、記事の数ではなく、選んだ言葉と、書いた中身にあります。",
        pains=[("書いた記事が、|読まれない", "検索した人の知りたいことと、書いたことがずれている", "上に出ているページを調べ、何を知りたい検索かを確かめます"),
               ("読まれても、|問い合わせがない", "依頼から遠い言葉で書いている", "依頼に近い言葉から、書く順番を決めます"),
               ("記事が増えて、|まとまりがない", "同じ疑問に、いくつものページが答えている", "似たページをまとめ、今あるページから直します")],
        lead="たくさん読まれる記事が、仕事につながるとは限りません。依頼に近い言葉から順に選び、御社の経験で答えます。記事を毎月1本つくり、今あるページも直します。",
        secs=["words", "only", "case", "wall", "vs"], case_cls="is-light",
        case_title="毎月数件だった|直接の問い合わせが、|10数件に。",
        case_say="ホームページのつくり直しと、検索から見つけてもらう計画を合わせた結果です。",
        vs_title="検索で見つかるまで、|数か月かかります。",
        price_title="毎月、|この4つを|続けます",
        works=[("検索される|言葉を調べる", "o-lens"), ("記事を|1本つくる", "o-note"), ("今あるページを|直す", "website"), ("見られた回数を|報告する", "o-letter")],
        note="別にかかるもの：2本目からの記事、撮影、ホームページのつくり直し。つくった記事は、解約したあともそのまま使えます。",
        steps=[("you", "相談"), ("we", "言葉の|調査"), ("you", "お話と|確認"), ("we", "公開・|報告")],
        term="最初の記事を公開するまでの期間は、お見積もりのときにお伝えします。",
        next="よく聞かれることを伺い、最初の記事の題を一緒に考えます。急ぐときは、検索広告をお勧めします。",
    ),
    "sns-ads": dict(
        fee_at="rb",
        pain_title="広告は見られたのに、|予約が増えないとき", pain_lead="見られたあとに何が起きているかで、直す所が変わります。",
        pains=[("「いいね」は付くのに、|予約がない", "反応を増やす設定で、広告を出している", "予約や問い合わせを目的にして、広告を出します"),
               ("初めはよかったのに、|反応が落ちた", "同じ画像を、同じ人に何度も見せている", "切り口の違う画像をつくり、入れ替えます"),
               ("若い人にしか|届かないと思う", "年代の思い込みで、SNSを外している", "来てほしい年代と地域に絞って、小さな予算で確かめます")],
        lead="SNSを見ている人は、何かを買うために開いているわけではありません。誰に見せるかと同じくらい、何を見せて手を止めてもらうかで、結果が変わります。",
        ask_after=("kengakukai", "写真の撮影も、|承ります。"),
        secs=["seitai", "make", "kengakukai", "numbers", "vs"],
        vs_title="初めて知ってもらうか、|つながりを続けるか。",
        note="広告費は、SNSの運営会社に支払う実費です。撮影が必要な場合は、別に見積もりをお出しします。",
        steps=[("you", "相談"), ("we", "計画と|見積もり"), ("you", "広告の|確認"), ("we", "配信・|見直し")],
        term="最初の広告を出すまでの期間は、お見積もりのときにお伝えします。",
        next="来てほしい人と地域を伺い、広告費の目安をお伝えします。ほかの方法が合うときは、そうお伝えします。",
    ),
    "sns": dict(
        fee_at="lb",
        pain_title="投稿しても、|反応がないとき", pain_lead="回数を増やす前に、何のための投稿かを分けて考えます。",
        pains=[("投稿しても、|反応がない", "お知らせと宣伝が、続いている", "見る人の役に立つ題材を、投稿の柱にします"),
               ("フォロワーは増えても、|来店につながらない", "投稿を見たあと、次にすることが分からない", "予約や道順へ進む言葉を、投稿に添えます"),
               ("担当者が忙しくなると、|止まってしまう", "その日の思いつきで、題材を探している", "年間の予定を先につくり、当社が週2回投稿します")],
        lead="宣伝ばかりのアカウントは、見続けてもらえません。誰の、どんなときに役立つ投稿かを決めてから、週2回の投稿を代わりに続けます。",
        ask_after=("calendar", ""),
        secs=["pillars", "calendar", "vs"],
        vs_title="つながり続けるなら|SNS運用、|急いで知らせるなら|SNS広告。",
        price_title="週2回の投稿を、|続ける料金",
        works=[("年間の予定を|立てる", "o-calendar"), ("画像と文章を|つくる", "o-note"), ("週2回、|投稿する", "o-talk"), ("毎月、反応を|報告する", "o-letter")],
        note="別にかかるもの：現地での撮影、広告の配信。",
        steps=[("you", "相談"), ("we", "企画と|見積もり"), ("you", "写真を|送る"), ("we", "投稿・|見直し")],
        term="最初の投稿までの期間は、お見積もりのときにお伝えします。",
        next="今の投稿を見て、何を投稿できそうかを一緒に考えます。ほかの方法が合うときは、そうお伝えします。",
    ),
    "strategy": dict(
        fee_at="rt",
        pain_title="施策を増やしても、|成果が出ないとき", pain_lead="誰に、何を伝えるかが決まっていないと、施策は1つずつ空回りします。",
        pains=[("広告もSNSもしたのに、|問い合わせが増えない", "誰に何を伝えるかが、施策ごとに違う", "来てほしい人と伝えることを決め、すべての施策をそろえます"),
               ("いつも、価格で|比べられてしまう", "お客様から見た違いが、言葉になっていない", "選んだお客様の理由を確かめ、違いを言葉にします"),
               ("何が効いているのか、|分からない", "数字を施策ごとに見て、売上とつなげていない", "売上から逆算して、毎月見る数字を決めます")],
        lead="広告やSNSを増やしても成果が出ないとき、原因は施策の手前にあるのかもしれません。誰に来てほしいか、なぜ御社が選ばれるのか。そこを決めてから、施策と予算を組みます。", hero="wide",
        ask_after=("tree", ""),
        secs=["tree", "issue", "stages", "env", "strong", "aim", "act", "meet", "keep"],
        price_title="計画と、|月1回の|打ち合わせの料金",
        works=[("お客様を|決める", "o-lens"), ("強みを|言葉にする", "o-note"), ("順番と予算を|決める", "o-calendar"), ("月1回、|見直す", "o-talk")],
        note="別にかかるもの：ホームページの制作や、広告の運用などの作業。",
        steps=[("you", "相談"), ("we", "ヒアリングと|整理"), ("you", "計画を|確かめる"), ("we", "毎月の|見直し")],
        term="計画をお渡しするまでの期間は、お見積もりのときにお伝えします。",
        next="今していることと困りごとを伺います。計画より先にすることがあれば、そうお伝えします。",
    ),
    "recruit-plan": dict(
        fee_at="rt",
        pain_title="採用しても、|人が足りない|ままのとき", pain_lead="応募の数を増やす前に、人が続かない理由を確かめます。",
        pains=[("採用しても、|すぐに辞めてしまう", "聞いていた仕事と、実際の仕事が違っている", "辞めた理由を伺い、求人の書き方と受け入れ方を直します"),
               ("応募はあるのに、|合う人と|出会えない", "来てほしい人を、年齢と経験だけで決めている", "長く働く人の、仕事の選び方から考えます"),
               ("いつも、急いで|募集している", "人が辞めてから、準備を始めている", "1年の予定を立て、募集の前に準備を終えます")],
        lead="採用は、入社がゴールではありません。長く働いている人は、なぜ続けているのか。辞めた人は、何が違ったのか。その理由から、来てほしい人、伝えること、募集の時期と予算を決めます。", hero="wide",
        ask_after=("sort", ""),
        secs=["need", "who", "three_r", "sort", "numbers", "stay", "start", "budget"],
        price_title="計画と、|月1回の|打ち合わせの料金",
        works=[("来てほしい人を|決める", "o-badge"), ("働く魅力を|言葉にする", "o-note"), ("時期と予算を|決める", "o-calendar"), ("月1回、|見直す", "o-talk")],
        note="別にかかるもの：採用ホームページの制作、広告の運用、採用代行。",
        steps=[("you", "相談"), ("we", "ヒアリングと|整理"), ("you", "計画を|確かめる"), ("we", "毎月の|見直し")],
        term="計画をお渡しするまでの期間は、お見積もりのときにお伝えします。",
        next="来てほしい人と時期を伺います。求人票を直すだけで足りるときは、そうお伝えします。",
    ),
    "recruit-site": dict(
        fee_at="lb",
        pain_title="応募はあるのに、|合う人と|出会えないとき", pain_lead="応募の数より先に、会社のどこを、誰に伝えるかを見直します。",
        pains=[("応募はあっても、|会社に合う人が|少ない", "来てほしい人が、社内でも言葉になっていない", "活躍している方の様子を伺い、来てほしい人を決めます"),
               ("面接や内定のあとに、|辞退される", "会社の中身が分からず、条件だけで比べられている", "仕事、人、目指すことを見せ、選ぶ理由をつくります"),
               ("入社しても、|早く辞めてしまう", "入る前の期待と、実際の仕事がずれている", "大変なことも載せ、分かったうえで応募してもらいます")],
        lead="求人票で伝わるのは、給与や勤務地などの条件です。条件だけで比べられると、御社で働く理由は伝わりません。誰に来てほしいかを決め、その人が応募を決めるまでの疑問に、6つのページで答えます。",
        ask_after=("pages", "会社のホームページが|なくても頼めます。"),
        secs=["first", "pages", "case", "real"],
        case_title="0件だった|直接の応募が、|毎月来るように|なりました。",
        price_title="つくる費用と、|毎月の管理",
        note="撮影と、ドメイン代などの実費は、別にかかります。",
        steps=[("you", "相談"), ("we", "無料の|見本"), ("you", "見本を見て|決める"), ("we", "制作・|公開")],
        next="職種と職場のことを伺い、無料の見本をつくります。頼むかどうかは、見てから決められます。",
    ),
    "recruit-ads": dict(
        fee_at="rt",
        pain_title="広告費をかけても、|採用に|つながらないとき", pain_lead="応募の数だけを見ていると、直す所を間違えます。",
        pains=[("載せたのに、|応募が来ない", "職種名が、仕事を探す人の使う言葉と違う", "検索される職種名にし、1つの求人に1つの職種で出します"),
               ("応募はあっても、|採用に|つながらない", "良いことだけを書き、期待とのずれが起きている", "大変なところと、必要な条件をはっきり書きます"),
               ("広告費だけが、|増えていく", "求人の中身を直す前に、予算を増やしている", "中身、応募の入り口、予算の順に直します")],
        lead="応募が来ない理由は、見られていないからとは限りません。開かれていないのか、応募の手前でやめているのか。止まっている所を確かめてから、広告と予算を直します。",
        ask_after=("cost", ""),
        secs=["numbers", "cost", "age"],
        works=[("出す場所を|決める", "o-lens"), ("広告文と画像を|つくる", "o-note"), ("地域と予算を|決める", "o-pin"), ("応募の数を|報告する", "o-letter")],
        note="広告費は、求人サイトやSNSの運営会社に支払う実費です。撮影が必要な場合は、別に見積もりをお出しします。",
        steps=[("you", "相談"), ("we", "計画と|見積もり"), ("you", "広告の|確認"), ("we", "配信・|見直し")],
        term="広告を出し始めるまでの期間は、お見積もりのときにお伝えします。",
        next="職種と地域を伺い、広告費の目安をお伝えします。求人票が先のときは、そうお伝えします。",
    ),
    "recruit-rpo": dict(
        fee_at="rt",
        pain_title="現場の仕事と、|採用の仕事が|重なっているとき", pain_lead="忙しい時期ほど、返事が遅れ、来てくれるはずの人が離れていきます。",
        pains=[("応募者への返事が、|遅れてしまう", "現場の仕事の合間に、1人で対応している", "お礼も日程の調整も、専任の担当者が引き受けます"),
               ("スカウトを送っても、|返事が来ない", "全員に、同じ文面を送っている", "経歴のどこを見て声をかけたかを、文面に書きます"),
               ("求人を出し直しても、|同じ結果になる", "辞退の理由が、どこにも残っていない", "段階ごとの人数と理由を記録し、求人票を直します")],
        lead="求人票の作成、スカウト、応募者への返事、日程の調整。専任の担当者が毎日の実務を引き受け、どこで人が離れているかも報告します。御社は、応募した方と話すことに時間を使えます。", hero="wide",
        ask_after=("letter", ""),
        secs=["days", "letter", "sheet", "numbers"],
        price_title="専任の担当者|1名の料金",
        works=[("求人票を|書く", "o-note"), ("合いそうな人に|声をかける", "o-letter"), ("応募者に|返事をする", "o-talk"), ("面接の日を|決める", "o-calendar")],
        note="一部だけなら、月20万円より安くお見積もりします。面接と採用の決定は、御社にお願いします。別にかかるもの：広告の配信と手数料。",
        steps=[("you", "相談"), ("we", "分担と|見積もり"), ("you", "文面を|確かめる"), ("we", "連絡を|始める")],
        term="連絡の代行を始めるまでの期間は、お見積もりのときにお伝えします。",
        next="任せたい仕事を伺い、分担と金額をお伝えします。一部の仕事だけでも構いません。",
    ),
    "marketing": dict(
        lead="よい仕事をしていても、知られていなければ選ばれません。ホームページ、地図、検索、広告、SNSの中から、必要なところを改善します。",
        menu={"strategy": "誰に、何を、どう届けるかを決める", "website": "頼む前の疑問に答える、6つのページ", "map": "近くで探す人に、地図で見つけてもらう", "seo": "検索で見つかる記事を、毎月1本",
              "search-ads": "今探している人に、広告を出す", "sns-ads": "まだ知らない地域の人に、知らせる", "sns": "週2回の投稿を、続ける"},
        cta="問い合わせが|増えない理由を、|一緒に確かめます。",
        spans=[(0, 25), (25, 25), (50, 50), (62, 38)],
        ease=[("見積もりが先", "追加の費用がかかるときは、先に金額をお伝えします。"),
              ("手元に残る", "ホームページはデータをお渡しします。広告やSNSのアカウントは、解約後もそのまま使えます。")],
        next="今の様子を伺い、どこから直すとよいかをお伝えします。1つだけ頼んでも構いません。",
    ),
    "recruit": dict(
        lead="よい職場でも、求人票の数行では伝わりません。採用ホームページ、求人原稿、広告、応募者への連絡の中から、必要なところを改善します。",
        menu={"plan": "来てほしい人の決め方から、入社したあとまで", "site": "会社に合う人と出会う、6つのページ", "jobads": "求人サイトやInstagramで、知らせる", "rpo": "求人票の作成から、応募者への返事まで"},
        cta="応募が来ない理由を、|一緒に確かめます。",
        spans=[(0, 25), (25, 50), (50, 50), (62, 38)],
        ease=[("見積もりが先", "追加の費用がかかるときは、先に金額をお伝えします。"),
              ("手元に残る", "採用ホームページはデータをお渡しします。広告のアカウントは、解約後もそのまま使えます。")],
        next="今の様子を伺い、どこから直すとよいかをお伝えします。1つだけ頼んでも構いません。",
    ),
}

ROAD_PICS = {"marketing": ("know", "find", "check", "o-phone"), "recruit": ("j-know", "j-decide", "o-talk", "o-badge")}


def sv_css():
    return "\n".join(f'    <link rel="stylesheet" href="css/{n}.css?v={asset_version(f"css/{n}.css")}">' for n in ("service", "service-scenes", "service-analysis", "service-depth", "service-think"))


def sv_more(label, rows):
    """開く欄：条件や細かい作業。rows は (名前, 中身の HTML)"""
    return f'<details class="sv-more"><summary>{e(label)}</summary><dl>{"".join(f"<div><dt>{e(t)}</dt><dd>{x}</dd></div>" for t, x in rows)}</dl></details>'


def sv_terms(text=SV_TERMS):
    return f'<ul class="sv-terms">{"".join(f"<li>{e(t)}</li>" for t in text.split("｜"))}</ul>'


def sv_split(items):
    """割合の棒：幅は金額の割合どおり。金額は棒の外に書く"""
    return f'<p class="sv-split" aria-hidden="true">{"".join(f"""<i style="flex: {v} 1 0"></i>""" for v in items)}</p>'


# 一覧の例に添える写真（支援先の写真ではないので「写真はイメージです」と添える）と、結果・依頼の前・当社がしたこと
CASE_BIG = {
    "koumuten": ("u-diy-tools", "木の板と電動の工具", "50% 50%", "6か月後、|見積もり依頼が|月平均9件に。", "紹介と折込チラシが頼りで、チラシの反応は年々減っていました。", "広告を車で40分以内の人に絞り、電話とLINEのボタンを画面の下に置きました。"),
    "seitai": ("u-folded-towels", "窓辺に重ねたタオル", "50% 60%", "初めての予約が、|約4倍に。", "近くに競合が増え、口コミとチラシの反応が減っていました。", "35〜65歳の地域の人に広告を見せ、LINEで予約できるようにしました。"),
    "kengakukai": ("b-kitchen-breakfast", "台所で朝食を用意する二人", "60% 50%", "見学会の予約が、|月平均15組に。", "折込チラシが、子育て世代に届きにくくなっていました。", "家事のしやすさや収納を見せる15秒の動画を、広告にしました。"),
    "reform": ("u-washitsu-shoji", "障子から日が入る和室", "50% 60%", "直接の問い合わせが、|毎月10数件に。", "15年ほど前のホームページを、少しずつ直して使っていました。", "すべてつくり直し、検索で見つけてもらう計画も一緒に考えました。"),
    "ryokan": ("u-ryokan-room", "座卓に茶器を置いた旅館の客室", "50% 60%", "0件だった|直接の応募が、|毎月来るように|なりました。", "", ""),
}


def sv_case_big(cid, href):
    """一覧の例：画面の端まで届く写真に、結果の札を重ねる。見出しは結果、したことは1行。前と後で数えたものが違う会社は、前の広告の件数と費用を、矢印で比べずに添える"""
    c = WEB_CASES[cid]
    name, alt, pos, title, was, did = CASE_BIG[cid]
    cost = "" if len(c["num"]) > 1 else f'<p class="sv-cards__cost">{"".join(f"<span>{e(t)}　{e(x)}</span>" for t, x in c["cost"])}</p>'
    said = next((v for k, v in c["rows"] if "声" in k), "")
    said_html = e(said.strip("「」").split("」「")[-1]).replace("40代〜60代", "<n-b>40代〜60代</n-b>")
    did = f'<dl class="sv-big__did"><div><dt>依頼の前</dt><dd>{e(was)}</dd></div><div><dt>当社がしたこと</dt><dd>{e(did)}</dd></div></dl>' if did else ""
    voice = f'<p class="sv-big__voice">「{said_html}」<small>担当者の声</small></p>' if said else ""
    return f"""<li><div class="sv-big__ph" style="--pos: {pos}">{photo(name, alt=alt, width=1920, height=1280, sizes="(max-width: 899px) 100vw, 64vw")}</div>
          <a href="{href}#case"><p class="wcase__who">{e(c["who"])}</p><h3>{lines_html(title)}</h3>{sv_nums(c)}{did}{cost}{voice}<span class="wmore">詳しく見る {ARROW}</span></a></li>"""


def sv_case_steps(cid):
    """例が1社だけの一覧（採用）で、結果の札の下に、依頼の前・したこと・そのあとを画面の見本つきで順に見せる"""
    c = WEB_CASES[cid]
    pics = [shot("d-company", "会社のホームページの見本。採用情報は、一番下の小さなリンクだけ"), shot("minamo-top-pc", "採用専用のホームページの見本"), ""]
    t, groups = c["voices"]
    xs = [x for _, g in groups for x in g]
    voice = f'<div class="sv-steps__said"><p>{e(t)}</p><ul>{"".join(f"<li>{e(x)}</li>" for x in xs)}</ul></div>'
    items = "".join(f'<li><h4>{e(k)}</h4><p>{e(v)}</p>{p or voice}</li>' for (k, v), p in zip(c["rows"], pics))
    return f'<div class="container"><ol class="sv-steps">{items}</ol></div>'


def sv_case(cid, title, ask="", fig="", say="", sid="case", cls=""):
    """支援した会社の例：数字が一番大きい。したことは見出しの1文、依頼の前・したこと・そのあとを3段で順に見せ、費用と担当者の声を添える。
    声のない会社は、結果の読み方（say）を同じ場所に置く"""
    c, key_mock = WEB_CASES[cid], "sc-redo" in fig
    side = f'<p class="sv-case__say">{e(say)}</p>' if say else ""
    for k, v in c["rows"]:
        if "担当者の声" in k:
            first, *tail = [x + "」" for x in v.split("」") if x]
            said = "".join(f'<p>{e(x).replace("ようになりました。」", "<wbr><n-b>ようになりました。」</n-b>")}</p>' for x in (first, *tail))
            side = f'<blockquote class="wcase__voice">{said}<cite>{e(k)}</cite></blockquote>'
    rows = [(k, e(v)) for k, v in c["rows"] if "声" not in k]
    cost = "".join(f'<div><dt>{e(t)}</dt><dd>{money(x)}</dd></div>' for t, x in c.get("cost", []))
    grid = f'<div class="sv-case__grid">{side}{f"""<dl class="sv-case__cost">{cost}</dl>""" if cost else ""}</div>' if side or cost else ""
    if "voices" in c:
        t, groups = c["voices"]
        grid = f'<div class="sv-voices"><p>{e(t)}</p><dl>{"".join(f"<div><dt>{e(k)}</dt>{chr(10).join(f'<dd>{e(x)}</dd>' for x in xs)}</div>" for k, xs in groups)}</dl></div>'
    return f"""    <section class="sv-sec sv-case{" " + cls if cls else ""}" id="{sid}">
      <div class="container reveal">
        <div class="sv-case__top{"" if fig else " sv-case__top--num"}"><div><p class="wcase__who">実際に支援した会社：{e(c["who"])}</p>
        <h2 class="sv-h">{lines_html(title)}</h2></div>
        {fig}<div class="sv-case__plate">{sv_nums(c)}</div>{"" if fig or cost or "voices" in c else side}</div>
        <ol class="sv-story">{"".join(f"<li><h3>{e(k)}</h3><p>{x}</p></li>" for k, x in rows)}</ol>
        {grid if fig or cost or "voices" in c else ""}
        <p class="wcase__note">{"画面はイメージです。" if key_mock else ""}結果は、業種や地域、時期によって変わります。</p>{ask}
      </div>
    </section>"""


def sv_fee(examples):
    """広告費と手数料：棒は割合どおり、金額は棒の外に書く"""
    top = max(t for _, _, t in examples)
    rows = "".join(f'<li style="--w: {t / top:.3f}">{sv_split((a, f))}<p class="sv-fee__two"><span>{a}万円</span><b>{f}万円</b></p><p class="sv-fee__sum">月<b>{t}</b>万円</p></li>' for a, f, t in examples)
    return f'<div class="sv-fee"><p class="sv-fee__key"><span>広告費</span><b>手数料</b></p><ul>{rows}</ul></div>'


def sv_bars(steps, spans):
    """始まるまでの期間：右へ進む帯。spans は（始まり, 長さ）で、8週間を100とする。最後の2つは続くので、右端まで伸ばす"""
    return f'<ol class="sv-bars">{"".join(f"""<li style="--s: {a}%; --w: {w}%"><b>{e(t)}</b><span>{e(x)}</span></li>""" for (t, x), (a, w) in zip(steps, spans))}</ol>'


def sv_lanes(steps):
    """お客様がすること・当社がすることを、2つの段に分けた流れ"""
    who = {"you": "お客様", "we": "当社"}
    items = "".join(f'<li class="is-{w}"><span class="visually-hidden">{who[w]}：</span><b>{"<br>".join(e(x) for x in t.split("|"))}</b></li>' for w, t in steps)
    return f'<div class="sv-lanes"><p aria-hidden="true">お客様</p><p aria-hidden="true">当社</p><ol>{items}</ol></div>'


def sv_term_bars():
    """ホームページの納期：公開までの期間を、3か月の幅の中に置く"""
    row = lambda t, x, a, b: f'<li style="--a: {a / 3:.1f}%; --b: {b / 3:.1f}%"><p><b>{e(t)}</b>{e(x)}</p><i></i></li>'
    return f'<ol class="sv-term">{row("公開まで", "2週間〜1か月ほど", 50, 100)}{row("取材や機能の追加があるとき", "2〜3か月ほど（取材も含む）", 200, 300)}</ol>'


def sv_people(key):
    xs = WEB_DETAIL[key]["people"]
    both = f'<p class="sv-people sv-people--both"><b>{lines_html("採用は、入社で終わりではありません。|長く働いてもらえるかまで|一緒に考えます。")}</b></p>' if WEB_DETAIL[key]["parent"] == "recruit" else ""
    return both + "".join(f'<p class="sv-people"><b>代表社員 {e(n)}</b><span>{e(t)}</span>{"" if i < len(xs) - 1 else """<a href="about.html">代表の紹介</a>"""}</p>' for i, (n, t) in enumerate(xs))


def sv_flow(key):
    """進み方と担当：相談の帯の前に、小さく置く。SNS運用は投稿1本ができるまでの受け渡し、ホームページは公開までの期間も見せる"""
    s = WEB_SHORT[key]
    if key == "sns":
        return sns_relay(WEB_DETAIL[key], f'<p class="sv-flow__term">{e(s["term"])}</p>{sv_people(key)}')
    fig, term = (sv_term_bars(), "") if key in ("website", "recruit-site") else ("", f'<p class="sv-flow__term">{e(s["term"])}</p>')
    return f"""    <section class="sv-sec" id="flow">
      <div class="container reveal sv-flow"><div><h2 class="sv-h">始まるまで</h2>{term}</div>
        <div>{sv_lanes(s["steps"])}{fig}{sv_people(key)}</div>
      </div>
    </section>"""


def sv_band(key, title):
    """相談の帯。上の縁に、うまくいった場面の人物を立たせる。返事の目安は人の確認 2026-12-25（「必ず」とは書かない）"""
    return f"""    <section class="sv-band" id="ask">
      <div class="container sv-band__who">{person("g-" + key)}</div>
      <div class="container reveal"><div><h2 class="sv-h">{lines_html(title)}</h2><p class="sv-band__next">{e(WEB_SHORT[key]["next"])}</p></div>
        <div class="whero__btn">{ask_btn(key, " btn--lg")}<p><span>ご相談とお見積りは無料です。</span><span>基本は24時間以内にお返事します。</span></p></div></div>
    </section>"""


def sv_name(t):
    """メニューの名前が2行になるときの切れ目（「・」のあとと、「ホームページ｜制作」）"""
    return t.replace("・", "・|").replace("ホームページ制作", "ホームページ|制作")


def sp_ask(key):
    """スマホだけに出す相談のボタン。最初の画面から次のボタンまでが遠いので、悩みと答えのすぐ下に置く"""
    return f'<div class="whero__btn sv-spask">{ask_btn(key)}</div>'


def sv_pains(key):
    """起きていること → よくある原因 → 当社がすること。右上に、お客様の目の前にある画面・紙（web_troubles.py）"""
    s = WEB_SHORT[key]
    rows = "".join(f'<li><h3>{lines_html(p)}</h3><p class="is-why"><small>よくある原因</small>{e(w)}</p><p class="is-do"><small>当社がすること</small>{e(a)}</p></li>' for p, w, a in s["pains"])
    return f"""    <section class="sv-sec" id="pains">
      <div class="container reveal sv-pains"><div><h2 class="sv-h">{lines_html(s["pain_title"])}</h2><p class="sv-lead">{e(s["pain_lead"])}</p></div>
        {sv_trouble(key)}
        <ol>{rows}</ol>{sp_ask(key)}</div>
    </section>"""


def sv_faq(items, tail=""):
    return f"""    <section class="sv-sec" id="faq">
      <div class="container container--narrow">
        <h2 class="sv-h reveal">よくあるご質問</h2>
        <div class="faq reveal">
{faq_html(items)}
        </div>{tail}
      </div>
    </section>"""


def sv_next(links, more=""):
    """合わせて使えるサービス：今ある絵の札。links は (行き先, 名前, 絵の名前の並び)"""
    items = "".join(f'<li><a href="{h}"><span class="sv-next__pics">{"".join(sv_pic(p) for p in ps)}</span><b>{lines_html(sv_name(t))}</b>{ARROW}</a></li>' for h, t, ps in links)
    return f"""    <section class="sv-sec sv-sec--soft" id="next">
      <div class="container reveal sv-next"><div><h2 class="sv-h">ほかのサービス</h2>{more}</div><ul class="is-{len(links)}">{items}</ul></div>
      <p class="container sv-made">見本の会社やお店の画面・書類・地図は、説明のためにつくったものです。</p>
    </section>"""


# ---------------------------------------------------------------- 絵（見本）
def sv_find():
    """検索した言葉・広告・開いたページ"""
    return fig("sv-find", shot("d-serp", "「給湯器 お湯が出ない」と検索して、修理会社の広告が一番上に出たところ", eager=True, cls="is-phone")
               + shot("hoshimizu-top-sp", "広告から開くページ。「お湯が出ない。直せます。」の見出しと電話番号", eager=True, cls="is-phone"), "検索した人が、修理会社のページを開くまで")


def sv_words():
    on = ["給湯器 お湯が出ない", "トイレ 水漏れ 修理", "排水 つまり みどり浜市"]
    off = ["給湯器 中古", "水道 求人", "つまり 自分で 直し方"]
    li = lambda xs: "".join(f"<li>{e(x)}</li>" for x in xs)
    return f"""    <section class="sv-sec sv-sec--soft" id="words">
      <div class="container reveal">
        <h2 class="sv-h">{lines_html("頼みたい人が使う|言葉を選んで、|広告を出します。")}</h2>
        <figure class="sv-words"><div><p>出す</p><ul>{li(on)}</ul></div><div class="is-off"><p>出さない</p><ul>{li(off)}</ul></div></figure>
      </div>
    </section>"""


def sv_works(items):
    """当社がすること：順に並べた4枚の札。絵は、画面・紙の重なりか、立体の物"""
    li = "".join(f"<li>{sv_pic(p)}<b>{lines_html(t)}</b></li>" for t, p in items)
    return f'<div class="sv-works"><p>当社がすること</p><ol>{li}</ol></div>'


SV_HERO = {"search-ads": sv_find, "website": website_hero, "map": map_hero, "seo": seo_hero, "sns-ads": sns_ads_hero, "sns": sns_hero, "strategy": strategy_hero,
           "recruit-plan": recruit_plan_hero, "recruit-site": recruit_site_hero, "recruit-ads": recruit_ads_hero, "recruit-rpo": recruit_rpo_hero}
_CASE_FIG = {"search-ads": sv_area, "website": rebuild_fig, "seo": lambda: "", "recruit-site": divide_fig}


def _vs(key):
    s = WEB_SHORT[key]
    body = sns_vs(key) if key in ("sns", "sns-ads") else vs_two([("search-ads", "早く|問い合わせがほしい", sv_curves("search-ads")), ("seo", "長く|問い合わせを得たい", sv_curves("seo"))], key)
    return sec("vs", s["vs_title"], body)


def _case(key):
    d, s = WEB_DETAIL[key], WEB_SHORT[key]
    return sv_case(d["case"][0], s["case_title"], ask_row(key, d["ask"]), _CASE_FIG[key](), s.get("case_say", ""), cls=s.get("case_cls", ""))


# 節の名前 → 組み立て（key を渡す）
SV_SECS = {
    "case": _case, "vs": _vs, "words": lambda k: sv_words() if k == "search-ads" else seo_intent(WEB_DETAIL[k]),
    "pages": lambda k: (website_design if k == "website" else recruit_site_design)(WEB_DETAIL[k]),
    "numbers": lambda k: {"search-ads": search_numbers, "sns-ads": sns_ads_numbers, "recruit-plan": recruit_plan_numbers, "recruit-ads": recruit_ads_numbers, "recruit-rpo": recruit_rpo_numbers}[k](WEB_DETAIL[k]),
    "seitai": lambda k: sv_case("seitai", "3か月後、|初めての予約が|約4倍に|なりました。", ask_row(k, WEB_DETAIL[k]["ask"]), ages_fig()),
    "kengakukai": lambda k: sv_case("kengakukai", "見学会の予約が、|月4組ほどから|月平均15組に|増えました。", fig=reel_fig(), sid="case2", cls="is-light"),
    **{n: (lambda k, f=f: f(WEB_DETAIL[k])) for n, f in dict(
        own=website_own, look=map_look, reply=map_reply, rank=map_rank, wall=seo_own, only=seo_only, make=sns_ads_angles, calendar=sns_calendar, pillars=sns_pillars,
        stages=strategy_flow, env=strategy_env, strong=strategy_strong, aim=strategy_aim, act=strategy_act, tree=strategy_tree, meet=strategy_meet, keep=strategy_keep, issue=strategy_issue, need=recruit_plan_need, stay=recruit_plan_stay, who=recruit_plan_who, sort=recruit_plan_whw, three_r=recruit_plan_three, start=recruit_plan_start, budget=recruit_plan_budget,
        first=recruit_site_first, real=recruit_site_real, sheet=recruit_rpo_sheet,
        cost=recruit_ads_cost, age=recruit_ads_age, days=recruit_rpo_scope, letter=recruit_rpo_reply).items()},
}


def sv_price(key):
    """料金：金額・条件・含む作業（絵）・別にかかるもの。残りの条件は開く欄にまとめる"""
    d, s = WEB_DETAIL[key], WEB_SHORT[key]
    if "plans" in d:
        return website_plans(d)
    monthly = any(n.startswith("月") for _, n, _ in d["price"])
    body = sv_fee(d["examples"]) if "examples" in d else ""
    if "scope" in d:
        body += scope_table(**d["scope"])
    if "works" in s:
        body += sv_works(s["works"])
    if "year" in d:
        make, care, _ = first_year(d)
        body += f'<p class="sv-year">1年目の合計<b>{make + care}</b>万円{"から" if "〜" in d["price"][1][2] else ""}<small>{e(d["year"])}</small></p>'
    rows = d.get("included", []) + [(t, d[k]) for k, t in (("please", "お願いすること"), ("without", "含まないもの"), ("unfit", "ほかの方法が合うとき")) if k in d]
    return f"""    <section class="sv-sec sv-sec--soft" id="price">
      <div class="container reveal">
        <div class="sv-price__top"><div><h2 class="sv-h">{lines_html(s.get("price_title", d["fee_title"]))}</h2>{sv_terms() if monthly else sv_terms("税別｜1回ごとの料金")}</div>
          <div><p class="wfee__price">{"".join(price_num(*p) for p in d["price"])}</p>{ask_btn(key)}</div></div>
        {body}
        <p class="sv-price__note">{FROM_ONE + "<br>" if any("〜" in u for *_, u in d["price"]) else ""}{e(s["note"])}</p>
        {sv_more("含むもの・お願いすること", [(t, menu_links(x, key)) for t, x in rows])}
      </div>
    </section>"""


# ---------------------------------------------------------------- 詳しいページ
def short_detail_sections(key):
    """詳しいページの中身（冒頭から、よくあるご質問とほかの方法まで）"""
    d, s = WEB_DETAIL[key], WEB_SHORT[key]
    menus = {m["id"]: m for m in WEB_MENU[d["parent"]]["menus"]}
    pname = dict(SERVICES)[d["parent"]]
    plans = d.get("plans")
    price = "".join(price_num(p["name"].replace("プラン", ""), *p["price"][0][1:]) for p in plans) if plans else "".join(price_num(*p) for p in d["price"])
    after, text = s.get("ask_after", ("", ""))
    ask = lambda n: f"""

    <section class="sv-ask"><div class="container">{ask_row(key, text or d["ask"])}</div></section>""" if n == after else ""
    secs = [SV_SECS[n](key) + ask(n) for n in s["secs"]]
    return f"""{sv_css()}
    <section class="sv-hero{" sv-hero--wide" if s.get("hero") == "wide" else ""}">
      <div class="container sv-hero__grid">
        <div class="sv-hero__text">
          <nav class="crumbs" aria-label="パンくずリスト"><a href="services.html">事業内容</a><span class="crumbs__sep" aria-hidden="true">/</span><a href="service-{d["parent"]}.html">{e(pname)}</a><span class="crumbs__sep" aria-hidden="true">/</span><span aria-current="page">{e(d["name"])}</span></nav>
          <h1><span class="whero__label">{e(d["name"])}</span><span class="sv-hero__copy">{lines_html(d["message"])}</span></h1>
          <div><p class="sv-hero__whom">{e(d["whom"])}</p>
          <p class="sv-hero__lead">{e(s["lead"])}</p>
          <div class="whero__btn">{ask_btn(key)}</div></div>
        </div>
        <div class="sv-hero__fig is-{s["fee_at"]}"><p class="sv-hero__fee wfee__price{" is-plans" if plans else ""}">{price}<small>税別</small></p>
        {SV_HERO[key]()}</div>
      </div>
    </section>

{sv_pains(key)}

{(chr(10) * 2).join(secs)}

{sv_price(key)}{ask("price")}

{sv_flow(key)}

{sv_band(key, d["cta"])}

{sv_faq(d["faq"])}

{sv_next([(menus[i]["href"], menus[i]["name"], [i]) for i in d["next"]], f'<a href="service-{d["parent"]}.html#menu" class="wmore">サービス一覧 {ARROW}</a>')}"""


# ---------------------------------------------------------------- 一覧
def _own_works(d):
    """集客：自分たちでつくっている実物。宿は、写真を想いの節に置くので、ここは場所を地図で見せる"""
    import japan_map

    def art(img, a):
        if img:
            return f'<img src="images/{img}" alt="{e(a)}" width="960" height="527" loading="lazy" decoding="async">'
        x, y = japan_map.project(138.945, 34.676)
        return (f'<svg class="sv-own__map" viewBox="{x - 250:.0f} {y - 170:.0f} 460 252" role="img" aria-label="{e(a)}"><image href="images/about/japan-dots.svg" width="{japan_map.W}" height="{japan_map.H}"/>'
                f'{_pin(round(x), round(y), 1.5, "s")}<text x="{x + 26:.0f}" y="{y - 18:.0f}">静岡県下田市</text></svg>')
    items = "".join(f'<li><a href="{href}">{art(img, a)}<b>{e(n)}</b><span>{e(kind)}</span></a></li>' for kind, n, _, href, img, a in WEB_WORKS)
    return sec("project", d["own_title"], f'<ul class="sv-own">{items}</ul><p class="sv-people"><span>代表の2人は、新規事業の立ち上げと、行政・データ分析の仕事をしてきました。</span><a href="about.html">代表の紹介</a></p>')


def _own_people(d):
    """採用：応募1件の広告費の実績（3職種）と、代表の2人の経歴"""
    rows = [x for x in WEB_AD_COST if x[0] in ("店舗スタッフ（アルバイト）", "介護", "施工管理")]
    people = "".join(f'<li><p>代表社員</p><h3>{e(p["name"])}</h3><p class="sv-way__sum">{lines_html(p["sum"])}</p><dl>{"".join(f"<div><dt>{e(t)}</dt><dd>{e(x)}</dd></div>" for t, x in p["way"])}</dl></li>' for p in WEB_PEOPLE)
    use = "".join(f"<li><b>{e(t)}</b><p>{e(x)}</p></li>" for t, x in WEB_PEOPLE_USE)
    return (sec("cost", AD_COST_TITLE, f'{ad_cost_bars(rows, "")}{AD_COST_NOTE}<a href="service-recruit-ads.html#cost" class="wmore">ほかの職種も見る {ARROW}</a>', "sv-sec--soft", AD_COST_LEAD) + "\n\n"
            + sec("project", d["own_title"], f'<ul class="sv-way">{people}</ul><div class="sv-use"><h3>だから、入社したあとまで考えます</h3><ol>{use}</ol></div><a href="about.html" class="wmore">代表の紹介 {ARROW}</a>', text=d["own_lead"]))


def short_index_sections(key, name, steps, faq, extra):
    d, s = WEB_INDEX[key], WEB_SHORT[key]
    ph, alt, w, h, pos = d["photo"]
    menus = {m["id"]: m for m in WEB_MENU[key]["menus"]}
    road = "".join(f"""<li style="--w: {30 - i * 7}px"><h3>{e(st["name"])}</h3>{sv_pic(ROAD_PICS[key][i])}<p>{lines_html(st["worry"].rstrip("。"))}</p><ul>{"".join(f'<li><a href="#menu-{m}"><span>{lines_html(sv_name(menus[m]["name"]))}</span>{ARROW}</a></li>' for m in st["menus"])}</ul></li>""" for i, st in enumerate(d["road"]))
    xs = WEB_INDEX_CASES[key]
    cases = "".join(sv_case_big(c, href) for c, href in xs)
    rows = "".join(f"""<li id="menu-{m["id"]}"><a href="{m["href"]}">{sv_pic(m["id"])}<b>{e(m["name"]).replace("・", "・<wbr>")}</b><span class="sv-menu__what">{e(s["menu"][m["id"]])}</span>{ARROW}</a></li>""" for m in WEB_MENU[key]["menus"])
    own = _own_works(d) if key == "marketing" else _own_people(d)
    ease = "".join(f"<li><b>{e(t)}</b><p>{e(x)}</p></li>" for t, x in s["ease"])
    other = "recruit" if key == "marketing" else "marketing"
    return f"""{sv_css()}
    <section class="sv-top">
      <div class="container sv-top__text">
        <h1><span class="whero__label">{e(name)}</span><span class="sv-hero__copy">{lines_html(d["message"])}</span></h1>
        <div><p class="sv-hero__whom">{e(d["whom"])}</p>
        <p class="sv-hero__lead">{e(s["lead"])}</p>
        <div class="whero__btn">{ask_btn(key)}</div></div>
      </div>
      <div class="sv-top__ph" style="--pos: {pos}">{photo(ph, alt=alt, width=w, height=h, lazy=False, priority=True)}</div>
    </section>

    <nav class="sv-nav" aria-label="このページの内容"><ul class="container">{"".join(f'<li><a href="#{i}">{t}{ARROW}</a></li>' for i, t in (("road", "悩みから選ぶ"), ("case", "支援した例"), ("menu", "サービス一覧"), ("faq", "よくあるご質問")))}</ul></nav>

    <section class="sv-sec sv-road" id="road">
      <div class="container reveal"><h2 class="sv-h">{lines_html(d["road_title"])}</h2></div>
      <div class="sv-road__fig">{road_svg()}<ol class="container">{road}</ol></div>
      <div class="container">{sp_ask(key)}</div>
    </section>

    <section class="sv-sec sv-big" id="case">
      <div class="container reveal"><h2 class="sv-h">支援した会社の例</h2></div>
      <ol>{cases}</ol>
      {sv_case_steps(xs[0][0]) if len(xs) == 1 else ""}
      <div class="container"><p class="wcase__note">写真と画面はイメージです。結果は、業種や地域、時期によって変わります。</p>{ask_row(key, d["ask"])}</div>
    </section>

{own}

    <section class="sv-sec sv-sec--soft" id="menu">
      <div class="container reveal">
        <h2 class="sv-h">サービス一覧</h2><p class="sv-lead">1つのサービスから依頼ができます。<br>料金は、それぞれのページに載せています。</p>
        <ul class="sv-menu">{rows}</ul>{ask_row(key, "どれを選ぶか迷ったら、|ご相談ください。")}
      </div>
    </section>

{web_why(key)}

    <section class="sv-sec" id="ease">
      <div class="container reveal"><h2 class="sv-h">{lines_html("小さく始めて、|合わなければやめられます")}</h2>
        {sv_bars([(a, b) for a, b, *_ in steps], s["spans"])}<p class="sv-flow__term">期間は、メニューや状況によって変わります。</p>
        <div class="sv-ease">{sv_month()}<ul>{ease}</ul></div></div>
    </section>

{sv_band(key, s["cta"])}

{sv_faq(faq, extra)}

{sv_next([(f"service-{other}.html", dict(SERVICES)[other], [m["id"] for m in WEB_MENU[other]["menus"]][:5])])}"""
