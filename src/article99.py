# 記事99：歯周病専門医がすすめるセルフケア用品
from parts import *
SLUG = '/recommended-oral-care-items/'
PFX = 'bestitems'
CAT = '歯ブラシ・電動歯ブラシ'
TITLE = '歯周病専門医がすすめるセルフケア用品｜まずそろえたい6つと、選び方のポイント'
DESC = '歯ブラシ、電動歯ブラシ、歯間ブラシ、フロス、ワンタフトブラシ、舌ブラシ。歯周病専門医が、毎日のセルフケアでまずそろえたい6つの道具と、選び方のポイントをまとめました。'
DATE = '2026年12月18日'
ISO = '2026-12-18'
MOD = '2026-12-21'

def C(h,p,u): return f'<article class="card"><h3><a href="{u}">{h}</a></h3><p>{p}</p></article>'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','明るい洗面台の上に、電動歯ブラシ、歯間ブラシ、フロス、歯ブラシなどのケア用品がきれいに並べられている写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['歯と歯のあいだの汚れは、<b>歯ブラシだけでは落としきれません</b>','まずそろえたいのは、<b>歯ブラシ＋歯間ブラシ（またはフロス）</b>の2つです','道具は、<b>自分の口に合ったサイズ</b>を選ぶことがいちばん大切です'])}

<p>歯周病を防ぐには、毎日のセルフケアが土台です。でも、お店にはたくさんの道具が並んでいて、迷ってしまいます。</p>
<p>このページでは、歯周病専門医の目で、<b>まずそろえたい6つの道具</b>を紹介します。</p>

<h2>まず、何をそろえればいいですか？</h2>
<table class="info"><colgroup><col style="width:34%"><col style="width:66%"></colgroup>
<thead><tr><th>道具</th><th>役割</th></tr></thead><tbody>
<tr><th scope="row">歯ブラシ</th><td>歯の表面の汚れを落とす。すべての基本</td></tr>
<tr><th scope="row">歯間ブラシ</th><td>歯と歯のすき間の汚れを落とす</td></tr>
<tr><th scope="row">フロス</th><td>すき間がせまいところに</td></tr>
<tr><th scope="row">ワンタフトブラシ</th><td>奥歯の裏や歯並びの悪いところに</td></tr>
<tr><th scope="row">舌ブラシ</th><td>口臭のもとになる舌の汚れに</td></tr>
<tr><th scope="row">電動歯ブラシ</th><td>短い時間で、むらなくみがける</td></tr>
</tbody></table>
<p>全部を一度にそろえる必要はありません。<b>歯ブラシと、歯間ブラシかフロス</b>から始めましょう。</p>
<p>歯と歯のあいだは、歯ブラシの毛が届きにくい場所です。歯周病はここから始まることが多いので、すき間のケアが欠かせません。</p>

<h2>歯ブラシと電動歯ブラシは？</h2>
<p>歯ブラシは、<b>かたさ「ふつう」</b>で、ヘッドが小さめのものを選びます。</p>
<p>電動歯ブラシなら、{plink('ソニッケアー','https://item.rakuten.co.jp/philips-japan/hx4031-24/')}のような音波式がおすすめです。当てるだけで、細かな振動が汚れを落とします。</p>
<div class="cards">
{C('歯ブラシの選び方','かたさは「ふつう」、毛は長めが正解。','/toothbrush/')}
{C('電動歯ブラシは必要？','選ぶなら「音波式」がおすすめ。','/electric-toothbrush/')}
{C('ソニッケアーとオーラルB','どっちがいい？違いを比べました。','/sonicare-vs-oralb/')}
</div>

<h2>歯と歯のあいだは、何で掃除しますか？</h2>
<p>すき間がある人は<b>歯間ブラシ</b>、せまい人は<b>フロス</b>を使います。</p>
<p>{plink('TePe 歯間ブラシ','https://item.rakuten.co.jp/iiha/24000182/')}は、サイズの種類が多く、自分のすき間に合うものを選べます。せまいところには、{plink('フロアフロス','https://item.rakuten.co.jp/d-fit/pppp25/')}のような、ふくらむタイプのフロスが使いやすいです。</p>
{f('fig1','明るい洗面台の鏡の前で、男性が歯間ブラシを奥歯のすき間に入れている口元のアップ写真','歯間ブラシは、すき間にすっと入るサイズを選びます。')}
<div class="cards">
{C('歯間ブラシの選び方','サイズは「小さいほうから試す」。','/interdental-brush/')}
{C('フロスの選び方','ワックスつきのものが使いやすい。','/floss-choice/')}
{C('フロスと歯間ブラシ、どっち？','すき間の広さで使い分けます。','/floss-or-interdental-brush/')}
</div>

<h2>ほかに、あると便利なものは？</h2>
<p>奥歯の裏や、歯が重なっているところには、{plink('ワンタフトブラシ','https://item.rakuten.co.jp/iiha/20000030/')}が届きます。</p>
<p>口臭が気になる人は、{plink('舌ブラシ','https://item.rakuten.co.jp/sg-line/shikien-sita-w1-premium-3/')}で、舌の汚れを奥から手前へやさしく落としましょう。</p>
<div class="cards">
{C('ワンタフトブラシの使いどころ','奥歯の裏、生えかけの歯、矯正中に。','/one-tuft-brush/')}
{C('舌ブラシは使うべき？','毎日、奥から手前へ軽く2〜3回。','/tongue-brush/')}
{C('寝る前のセルフケアの順番','フロス→歯ブラシ→舌ブラシ。','/bedtime-routine/')}
</div>
{tip('道具をそろえても、歯石は自分では取れません。3〜4か月に1回は歯科医院で、歯石の除去とチェックを受けましょう。','定期検診も')}

<h2>専門医が毎日使っている道具は？</h2>
{voice('歯ブラシ、舌ブラシ、フロスはマストです。歯みがき粉は、スーパースマイルがマスト。')}
<p>これまでの話をまとめると、専門医の毎日の道具は次のとおりです。</p>
<table class="info"><colgroup><col style="width:30%"><col style="width:70%"></colgroup>
<thead><tr><th>道具</th><th>使い方</th></tr></thead><tbody>
<tr><th scope="row">歯ブラシ</th><td>Ciメディカルの700シリーズ（ふつう）。職場は手みがき、家は電動で交互に</td></tr>
<tr><th scope="row">舌ブラシ</th><td>毎日使う</td></tr>
<tr><th scope="row">フロス</th><td>毎日、夜と朝。昼も気になって使う</td></tr>
<tr><th scope="row">歯間ブラシ</th><td>基本は4S</td></tr>
<tr><th scope="row">歯みがき粉</th><td>スーパースマイル</td></tr>
<tr><th scope="row">キシリトールガム</th><td>毎日かむ</td></tr>
</tbody></table>
<p>みがく回数は、朝・昼・晩の3回です。歯ブラシは1か月に1回、交換しています。</p>
<h2>この記事で紹介した商品</h2>
{shop([('Ci 700 歯ブラシ（ふつう）', '歯周病専門医がふだん使っている歯ブラシです。', 'https://item.rakuten.co.jp/kzstore/4571195651699-10/'), ('ソニッケアー','音波式の電動歯ブラシ。当てるだけでむらなくみがけます。','https://item.rakuten.co.jp/philips-japan/hx4031-24/'),('TePe 歯間ブラシ','サイズが豊富で、自分のすき間に合わせて選べます。','https://item.rakuten.co.jp/iiha/24000182/'),('フロアフロス','ふくらむタイプのフロス。せまいすき間に。','https://item.rakuten.co.jp/d-fit/pppp25/'),('ワンタフトブラシ','奥歯の裏や、歯並びの悪いところに。','https://item.rakuten.co.jp/iiha/20000030/'),('舌ブラシ W-1','舌の汚れをやさしく落とします。','https://item.rakuten.co.jp/sg-line/shikien-sita-w1-premium-3/')])}

{today(['今夜から、歯ブラシのあとに歯間ブラシかフロスを1回使う','歯ブラシの毛が開いていたら、新しいものに替える','次の歯科検診で、自分に合う歯間ブラシのサイズを聞く'])}
{consult('歯ぐきから血が出る、歯がぐらぐらする、口臭が続く。こんなときは歯周病が進んでいるかもしれません。歯科医院に相談してください。')}
'''
