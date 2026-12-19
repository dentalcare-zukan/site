# 記事97：がん治療と口のケア まとめ
from parts import *
SLUG = '/cancer-oral-care-guide/'
PFX = 'cancerguide'
CAT = 'がん治療と口のケア'
TITLE = 'がん治療と口のケア まとめ｜治療前・治療中・治療後にすること'
DESC = '頭や首のがん治療を受けた歯周病専門医が、治療前・治療中・治療後に役立った口のケアと体のケアの記事をまとめました。時期ごとに、いま読むべき記事が分かります。'
DATE = '2026年12月18日'
MOD = '2026-12-19'
ISO = '2026-12-18'

def C(h,p,u): return f'<article class="card"><h3><a href="{u}">{h}</a></h3><p>{p}</p></article>'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','朝の光が入る窓辺のテーブルに、白いマグカップとノート、小さな観葉植物が置かれている静かな写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['治療の<b>前</b>に歯科へ行くことが、治療中・治療後の口のトラブルを減らします','治療<b>中</b>は、口の乾き・口内炎・食事の工夫がいちばんの課題です','治療<b>後</b>は、むし歯・あごの骨・体力の回復を、長い目で見ていきます'])}

<p>このサイトでは、頭や首のがん治療を受けた私自身の経験から、口と体のケアの記事を書いてきました。</p>
<p>このページは、その<b>まとめ</b>です。いまの時期に合わせて、読みたい記事を探してください。</p>
{voice('首の両側を手術したので、入院中は首を大きく動かさないように過ごしました。')}

<h2>治療の前に、何をしておけばいいですか？</h2>
<p>いちばん大切なのは、<b>治療が始まる前に歯科を受診する</b>ことです。治療が始まってからでは、できない処置があります。</p>
<div class="cards">
{C('放射線治療の前に、歯科でしておくこと','抜歯や金属のつめものの交換など、治療前にしかできないことをまとめました。','/before-head-neck-radiation/')}
{C('入院するとき、あってよかった持ち物','首の手術やがん治療で入院するときに、実際に役立ったものです。','/hospital-packing-list/')}
</div>

<h2>治療中に困ることは、何ですか？</h2>
<p>放射線や抗がん剤の治療中は、口の中のトラブルが一気に増えます。<b>つらいときは我慢しない</b>ことが大切です。</p>
<div class="cards">
{C('口が乾く・唾液がネバネバする','唾液が減ったときの対策と、保湿の道具。','/radiation-dry-mouth/')}
{C('放射線治療中の口内炎','どれくらいひどくなるのか、痛みとどう付き合うか。','/radiation-mouth-sores/')}
{C('のどが痛い時期の食事','飲みこみにくいときに食べやすいもの。','/eating-when-swallowing-hurts/')}
{C('味がしない。味覚はいつ戻る？','味覚が変わる理由と、戻るまでの目安。','/taste-recovery/')}
{C('体重を落とさない栄養のとり方','食べられない時期の栄養のおぎない方。','/keep-weight-during-treatment/')}
{C('痰が増える・吐き気・便秘','治療中に多い体のトラブルの対処法。','/phlegm-during-radiation/')}
</div>
{f('fig1','明るいダイニングで、やわらかなポタージュスープが器に入り、木のスプーンが添えられている写真','食べられない時期は、やわらかく飲みこみやすいものを。')}

<h2>治療のあとは、何に気をつけますか？</h2>
<p>治療が終わっても、口と体のケアは続きます。とくに放射線治療のあとは、<b>むし歯とあごの骨</b>に一生注意が必要です。</p>
<div class="cards">
{C('唾液が減った口は、むし歯が進みやすい','治療後のむし歯を防ぐ毎日のケア。','/radiation-caries/')}
{C('放射線治療のあと、歯を抜いても大丈夫？','あごの骨を守るために知っておくこと。','/teeth-after-head-neck-radiation/')}
{C('歯医者には何か月ごとに行く？','治療後の定期検診の目安。','/dental-checkups-after-head-neck-radiation/')}
{C('口が開けにくい（開口障害）','口を開ける練習のやり方。','/mouth-opening-exercise/')}
{C('首の手術のあと、声がかすれる','声帯の動きと、声の回復。','/hoarse-voice-after-neck-surgery/')}
{C('首の感覚がない・こわばる','頸部郭清のあとのしびれやこりへの対処。','/neck-numbness-after-neck-dissection/')}
</div>

<h2>体力と生活を戻すには？</h2>
<p>口のケアと同じくらい大切なのが、<b>体力と生活のリズム</b>を取り戻すことです。</p>
<div class="cards">
{C('落ちた体力と筋肉を戻す','HIITウォーキングとミトコンドリアの話。','/hiit-walking-after-cancer-treatment/')}
{C('睡眠負債は返すのが大変','睡眠3〜4時間を10年続けた私が気づいたこと。','/sleep-debt-oura/')}
{C('仕事に戻るときに気をつけること','復職のペースと、疲れとの付き合い方。','/back-to-work-after-cancer-treatment/')}
{C('食後の血糖値を測ってみた','センサーで分かった食事と運動のコツ。','/post-meal-blood-sugar-libre/')}
</div>
{tip('このページの記事は、私の経験と研究をもとにした一般的な情報です。治療の内容や体の状態は人によって違います。必ず主治医や歯科医師と相談してください。','主治医と相談を')}

<h2>ほかの症状は、どこで調べられますか？</h2>
<p>上で紹介した記事のほかにも、治療中・治療後の困りごとを記事にしています。<b>気になる症状</b>から選んでください。</p>
<table class="info"><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<thead><tr><th>分野</th><th>記事</th></tr></thead><tbody>
<tr><th scope="row">抗がん剤の副作用</th><td><a href="/chemo-numbness-frozen-gloves/">手足のしびれと冷却（フローズングローブ）</a><br><a href="/cisplatin-numbness-cooling/">シスプラチンのしびれ</a><br><a href="/cisplatin-tinnitus-hearing/">耳鳴り・聞こえにくさ</a><br><a href="/nausea-during-cancer-treatment/">吐き気</a><br><a href="/constipation-during-cancer-treatment/">便秘</a><br><a href="/fatigue-during-cancer-treatment/">疲れ・だるさ</a></td></tr>
<tr><th scope="row">口とのど</th><td><a href="/hangeshashinto-mouth-sores/">半夏瀉心湯と口内炎</a><br><a href="/zinc-taste-supplement/">亜鉛サプリと味覚</a><br><a href="/thickener-choice/">とろみ剤の選び方</a><br><a href="/bad-breath-after-radiation/">放射線治療のあとの口臭</a><br><a href="/cough-after-throat-radiation/">のどがチクッとして咳が出る</a></td></tr>
<tr><th scope="row">皮膚・髪</th><td><a href="/skin-care-during-treatment/">肌の乾燥・かゆみ</a><br><a href="/cetuximab-skin-dryness-rash/">アービタックスの皮膚の変化</a><br><a href="/hair-loss-during-chemotherapy/">髪が抜けたら</a><br><a href="/hair-loss-hat-scalp-sunscreen/">帽子・ストールと日焼け対策</a></td></tr>
<tr><th scope="row">首の手術のあと</th><td><a href="/neck-shoulder-after-neck-dissection/">首や肩のこわばり</a><br><a href="/neck-scar-care/">傷あとのケア</a></td></tr>
<tr><th scope="row">眠り</th><td><a href="/sleep-during-treatment/">治療中に眠れないとき</a><br><a href="/sleep-bruxism-and-sleep-quality/">歯ぎしりと眠りの浅さ</a><br><a href="/blackout-curtain-gap-sleep/">寝室を暗くする工夫</a><br><a href="/front-open-recovery-wear/">前開きのリカバリーウェア</a></td></tr>
<tr><th scope="row">体と食事</th><td><a href="/exercise-after-cancer-treatment/">体力を戻す運動</a><br><a href="/oura-apple-watch-withings/">健康ガジェットで分かること</a><br><a href="/home-blood-pressure-monitor/">家庭用血圧計</a><br><a href="/low-glycemic-japanese-meals/">血糖値を上げにくい日本食</a><br><a href="/sauna-mitochondria/">サウナとミトコンドリア</a><br><a href="/raise-core-body-temperature/">深部体温は上げられる？</a><br><a href="/broccoli-sprout-sulforaphane/">ブロッコリースプラウト</a></td></tr>
</tbody></table>
<p>どの記事も、私が治療を受けたときに調べたことや、感じたことをもとにしています。</p>

<h2>口のケアで、まずそろえたいものは？</h2>
<p>治療中・治療後の口は、とてもデリケートです。<b>やわらかく、刺激の少ない道具</b>を選びましょう。</p>
<p>{plink('TePe スペシャルケア','https://item.rakuten.co.jp/iiha/20001099/')}のような超やわらかい歯ブラシは、口内炎があるときでも使いやすいです。</p>
<p>食べられない時期の栄養には、{plink('ザバス ホエイプロテイン100','https://item.rakuten.co.jp/rakuten24/e535922h/')}のようなプロテインも助けになります。</p>

<h2>この記事で紹介した商品</h2>
{shop([('TePe スペシャルケア','とてもやわらかい毛の歯ブラシ。口内炎や治療中の口に。','https://item.rakuten.co.jp/iiha/20001099/'),('ザバス ホエイプロテイン100','食べられない時期の、たんぱく質の補給に。','https://item.rakuten.co.jp/rakuten24/e535922h/'),('オーラリング','治療後の睡眠や回復を、毎朝数字で確かめられます。','https://item.rakuten.co.jp/ouraring/or5_silver/')])}

{today(['がん治療が決まったら、まず歯科を受診する','いまの時期に合う記事を、1つ読んでみる','つらい症状は、我慢せず主治医に伝える'])}
{consult('口の痛み、乾き、飲みこみにくさが続くときは、がんの主治医と歯科医師の両方に相談してください。')}
'''
