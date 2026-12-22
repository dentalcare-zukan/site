# 記事52：放射線治療のあと、口が乾く・唾液がネバネバする
from parts import *
SLUG = '/radiation-dry-mouth/'
PFX = 'rtdry'
CAT = 'がん治療と口のケア'
TITLE = '放射線治療のあと、口が乾く・唾液がネバネバする｜治療を受けた歯周病専門医の体験とケア'
DESC = '頭や首の放射線治療のあと、口が乾き、唾液がネバネバしてのどにはりつくことがあります。咽頭がんの治療を受けた歯周病専門医が、なぜ起こるのか、どうやわらげるかを体験とともに紹介します。'
DATE = '2026年12月15日'
ISO = '2026-12-15'
MOD = '2026-12-22'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','朝のベッドサイドのテーブルに、水の入ったガラスの水差しとグラスが置かれた写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['放射線で<b>唾液をつくる場所</b>が傷つくため、口が乾きます','ネバネバは、<b>こまめな水分と塩水うがい</b>で流します','乾きには、<b>保湿ジェル</b>や加湿で、楽になる方法を探します'])}

<p>口がカラカラで、パンが飲みこめない。ネバネバした唾液が、のどにはりつく。</p>
<p>私は咽頭がんで、首の両側に放射線治療を受けました。この記事は、そのときの体験から書いています。</p>

<h2>なぜ、口が乾くのですか？</h2>
<p>放射線が、<b>唾液をつくる場所（唾液腺）</b>に当たるからです<sup>[1]</sup>。</p>
<div class="cards">
<article class="card"><h3>耳下腺</h3><p>耳の前にあります。<b>さらさらの唾液</b>をつくり、放射線の影響を受けやすい場所です。</p></article>
<article class="card"><h3>顎下腺・舌下腺</h3><p>あごの下や舌の下にあります。ふだん、口をうるおす唾液の多くをつくっています。</p></article>
</div>
<p>さらさらの唾液が減ると、<b>ねばねばの唾液</b>が残ります。だから、乾いているのにネバネバする、という状態になります。</p>
<p>最近の放射線治療では、耳下腺に当たる量をできるだけ減らします。そのほうが、乾きが軽くなると報告されています<sup>[2]</sup>。</p>
{voice('私の場合、顎下腺と舌下腺は照射の範囲に入りました。耳下腺は、一部を外してもらっています。治療の途中から、ネバネバの唾液がのどにはりつき、それを飲みこむと吐き気が出ることもありました。')}

<h2>乾きは、どう変わっていきますか？</h2>
<p>多くの人で、<b>治療中から乾きが強く</b>なり、そのあと少しずつ変わります<sup>[1]</sup>。</p>
<div class="cards">
<article class="card"><h3>治療中</h3><p>だんだん乾き、唾液がネバネバしてきます。口内炎も重なります。</p></article>
<article class="card"><h3>治療直後</h3><p>乾きとネバネバが、いちばんつらい時期です。</p></article>
<article class="card"><h3>数か月〜2年</h3><p>耳下腺が守られた人では、乾きが少しずつ軽くなることがあります<sup>[2]</sup>。</p></article>
<article class="card"><h3>そのあと</h3><p>元どおりにはならず、乾きが残ることも少なくありません<sup>[1]</sup>。</p></article>
</div>
<p>回復のしかたは、照射の範囲や量で大きく変わります。自分の場合はどうなりそうか、放射線科の医師に聞いておくと安心です。</p>
{f('fig1','白い器に盛ったつやのある卵かけご飯と、木のスプーンが置かれた写真','水分の多い、なめらかな食事は飲みこみやすくなります。')}

<h2>ネバネバの唾液は、どうすればいいですか？</h2>
<p><b>水分で薄めて、流す</b>ことが基本です<sup>[3]</sup>。</p>
<table class="info"><colgroup><col style="width:32%"><col style="width:68%"></colgroup>
<thead><tr><th>方法</th><th>やり方</th></tr></thead><tbody>
<tr><th scope="row">こまめな水分</th><td>ひと口ずつ、こまめに水を飲みます。甘い飲み物はさけます</td></tr>
<tr><th scope="row">塩水うがい</th><td>水500mlに塩小さじ1弱（約0.9%）を溶かし、やさしくうがいします<sup>[3]</sup></td></tr>
<tr><th scope="row">部屋の加湿</th><td>とくに寝るときは、加湿器で乾燥を防ぎます</td></tr>
<tr><th scope="row">食事の工夫</th><td>汁気が多く、なめらかなものを選びます。パンなど乾いたものは、飲み物と一緒に</td></tr>
</tbody></table>
{voice('唾液が出なくて、パンはまったく飲みこめませんでした。卵かけご飯のように、なめらかにすると食べやすかったです。塩水でうがいをしたとき、のどの奥でかすかに塩の味を感じて、味覚が戻ってきたとわかったのもうれしい出来事でした。')}

<h2>乾きをやわらげる道具は？</h2>
<p><b>保湿ジェル</b>、スプレー、ガムなどがあります。</p>
<p>研究では、どれがいちばん効くかは、はっきりしていません<sup>[4]</sup>。使ってみて、自分が楽になるものを選びましょう。</p>
<table class="info"><colgroup><col style="width:32%"><col style="width:68%"></colgroup>
<thead><tr><th>道具</th><th>使い方</th></tr></thead><tbody>
<tr><th scope="row">保湿ジェル</th><td>舌や頬の内側に、うすくのばします。寝る前に使うと、夜の乾きが楽になります</td></tr>
<tr><th scope="row">ガム</th><td>かむと、残った唾液腺から唾液が出やすくなります。口内炎が治ってから使います</td></tr>
<tr><th scope="row">加湿器</th><td>寝室の乾燥を防ぎます。朝の口の乾きが変わります</td></tr>
</tbody></table>
<p>保湿ジェルでは、{plink('オーラルアクアジェル','https://item.rakuten.co.jp/officekanna/4548161163241/')}が、歯科医院でもよく使われています。</p>
<p>歯みがき粉は、<b>泡立ちやすいもの</b>を選ぶと、乾いた口でもみがきやすくなります。私は{plink('ピュオーラ 超密着ホイップハミガキ','https://item.rakuten.co.jp/fines-f/4901301468420/')}（花王）を使っています。</p>
{voice('放射線治療のあと、口が乾いているときは、この歯みがき粉が使っていていいと思いました。少し水を加えると泡立つからです。')}
{f('fig2','洗面台に、水の入ったグラスと小さな塩のびんが並んだ清潔な写真','塩水うがいは、ネバネバを流すのに役立ちます。')}

<h2>歯への影響はありますか？</h2>
<p>あります。唾液が減ると、<b>むし歯が早く進みやすく</b>なります<sup>[1]</sup>。</p>
<p>予防のしかたは、<a href="/radiation-caries/">唾液が減った口のむし歯予防</a>で紹介しています。治療の前の準備は、<a href="/before-head-neck-radiation/">頭や首の放射線治療の前に、歯科でしておくこと</a>をご覧ください。</p>

<h2>この記事で紹介した商品</h2>
{shop([('ピュオーラ 超密着ホイップハミガキ クリアリッチミント', '花王の薬用ハミガキです。少し水を加えると泡立ち、乾いた口でもみがきやすいです。', 'https://item.rakuten.co.jp/fines-f/4901301468420/'),('オーラルアクアジェル', '口の中をうるおす保湿ジェルです。舌や頬の内側にのばして使います。', 'https://item.rakuten.co.jp/officekanna/4548161163241/'),('キシリトールガム 歯科専用 ボトル', 'キシリトール100%のガムです。かむことで、唾液が出やすくなります。', 'https://item.rakuten.co.jp/d-fit/hhhh57/')])}

{today(['水を入れたボトルを、いつも手もとに置く','塩水うがいを、食後と寝る前にする','寝室に加湿器を置き、寝る前に保湿ジェルを使う'])}
{consult('口の乾きで食事がとれない、体重が減っていく、口内炎がひどい、飲みこむとむせる。こんなときは、がんの主治医と歯科医院に相談してください。乾きをやわらげる薬が使えることもあります。')}

{refs(['Jensen SB, Pedersen AML, Vissink A, et al. A systematic review of salivary gland hypofunction and xerostomia induced by cancer therapies: prevalence, severity and impact on quality of life. Support Care Cancer. 2010;18(8):1039-1060.','Nutting CM, Morden JP, Harrington KJ, et al. Parotid-sparing intensity modulated versus conventional radiotherapy in head and neck cancer (PARSPORT): a phase 3 multicentre randomised controlled trial. Lancet Oncol. 2011;12(2):127-136.','Elad S, Cheng KKF, Lalla RV, et al. MASCC/ISOO clinical practice guidelines for the management of mucositis secondary to cancer therapy. Cancer. 2020;126(19):4423-4431.','Furness S, Worthington HV, Bryan G, Birchenough S, McMillan R. Interventions for the management of dry mouth: topical therapies. Cochrane Database Syst Rev. 2011;(12):CD008934.'])}
'''
