# 記事58：がん治療中・治療後に眠れないとき
from parts import *
SLUG = '/sleep-during-treatment/'
PFX = 'sleep'
CAT = 'がん治療と口のケア'
TITLE = 'がん治療中・治療後に眠れないとき｜咳や口の乾きで眠れなかった歯周病専門医の工夫'
DESC = 'がんの治療中や治療後は、咳や口の乾き、不安などで眠れなくなることがあります。咽頭がんの治療を受けた歯周病専門医が、眠りを助ける工夫と、研究で効果が確かめられている方法を紹介します。'
DATE = '2026年12月16日'
ISO = '2026-12-16'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','夜の寝室で、ベッドサイドの小さな明かりが白いシーツをやわらかく照らしている写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['がん治療中に眠れなくなる人は、<b>めずらしくありません</b>','咳や口の乾きには、<b>加湿と枕もとの水</b>が助けになります','<b>起きる時間をそろえる</b>ことが、眠りを整える近道です'])}

<p>咳が止まらなくて眠れない。やっと眠れても、数時間で目が覚めてしまう。</p>
<p>私も咽頭がんの治療中から治療後にかけて、まともに眠れない日が続きました。</p>
<p>この記事では、眠れないときに役立った工夫を紹介します。</p>

<h2>なぜ、眠れなくなるのですか？</h2>
<p>がんの治療中は、眠りをさまたげる原因が<b>いくつも重なり</b>ます<sup>[1]</sup>。</p>
<div class="cards">
<article class="card"><h3>体の症状</h3><p>咳、痛み、口の乾き、夜中のトイレなどで、目が覚めやすくなります。</p></article>
<article class="card"><h3>気持ち</h3><p>治療や再発への不安で、頭がさえて眠れなくなります。</p></article>
<article class="card"><h3>生活のリズム</h3><p>入院や通院、昼寝で、寝る時間と起きる時間がずれていきます。</p></article>
</div>
{voice('治療後はずっと咳が出て、ベッドに入るのが夜中の3時ごろになる日がほとんどでした。そして、何時に寝ても6時間ほどで目が覚めてしまいました。家族のこともあって、朝は起きなければなりません。')}

<h2>咳や口の乾きで眠れないときは？</h2>
<p><b>のどと口をうるおす</b>ことが、まず役に立ちます。</p>
<table class="info"><colgroup><col style="width:30%"><col style="width:70%"></colgroup>
<thead><tr><th>工夫</th><th>やり方</th></tr></thead><tbody>
<tr><th scope="row">加湿</th><td>寝室の湿度を50〜60%に保ちます。乾燥は咳を出やすくします</td></tr>
<tr><th scope="row">枕もとの水</th><td>夜中に目が覚めたら、ひと口ずつ飲めるように置いておきます</td></tr>
<tr><th scope="row">上半身を少し高く</th><td>枕やクッションで少し起こすと、唾液やたんがのどにたまりにくくなります</td></tr>
<tr><th scope="row">口の保湿</th><td>寝る前に保湿ジェルをぬると、夜中の乾きが楽になります</td></tr>
</tbody></table>
<p>口の乾きのケアは、<a href="/radiation-dry-mouth/">放射線治療のあとに口が乾くとき</a>でくわしく紹介しています。</p>
{f('fig1','寝室の木の床に置かれた白い加湿器から、やわらかい蒸気が立ちのぼっている写真','寝室の加湿は、咳と口の乾きの両方に役立ちます。')}

<h2>眠りを整えるには、何が効きますか？</h2>
<p>研究で効果が確かめられているのは、<b>不眠のための認知行動療法</b>です<sup>[2]</sup>。</p>
<p>難しく聞こえますが、中心になるのは、次のような生活の工夫です。</p>
<table class="info"><colgroup><col style="width:34%"><col style="width:66%"></colgroup>
<thead><tr><th>ポイント</th><th>やり方</th></tr></thead><tbody>
<tr><th scope="row">起きる時間をそろえる</th><td>寝た時間にかかわらず、毎朝同じ時間に起きます</td></tr>
<tr><th scope="row">眠くなってから寝る</th><td>眠くないのにベッドで横になり続けないようにします</td></tr>
<tr><th scope="row">ベッドは眠る場所</th><td>ベッドで長くスマホを見たり、考えごとをしたりしないようにします</td></tr>
<tr><th scope="row">昼寝は短く</th><td>昼寝をするなら、午後の早い時間に20〜30分までにします</td></tr>
</tbody></table>
<p>がんの治療を受けた人でも、この方法で眠りが改善したと報告されています<sup>[2]</sup>。病院によっては、専門の外来で受けられます。</p>
{f('fig2','ベッドサイドのテーブルに、水の入ったグラスと耳栓のケースが置かれた写真','枕もとに水を置いておくと、夜中の乾きに対応できます。')}

<h2>音や光が気になるときは？</h2>
<p>入院中や、家族と生活リズムがずれるときは、<b>耳栓</b>が役に立ちます。</p>
<p>遮光カーテンやアイマスクで光を防ぐのも、目が覚めにくくなる工夫です。</p>

<h2>この記事で紹介した商品</h2>
{shop([('ダイニチ ハイブリッド式加湿器 LXタイプ', '静かで加湿量の多い加湿器です。寝室の乾燥を防ぎ、咳や口の乾きをやわらげます。', 'https://item.rakuten.co.jp/biccamera/4951272037286/'),('モルデックス 耳栓 メテオ（10ペア）', 'やわらかく、遮音性の高い使い捨ての耳栓です。入院中や家族と時間がずれるときに。', 'https://item.rakuten.co.jp/elifestore/moldex-mt-10/')])}

{today(['毎朝の起きる時間を決めて、そろえる','寝室に加湿器を置き、枕もとに水を用意する','眠れないときは、いったんベッドを出て、眠くなってから戻る'])}
{consult('眠れない日が何週間も続く、昼間に強い眠気や気分の落ちこみがある、咳で眠れない状態が続く。こんなときは、がんの主治医に相談してください。睡眠薬などは、自己判断で使わないようにしましょう。')}

{refs(['Howell D, Oliver TK, Keller-Olaman S, et al. Sleep disturbance in adults with cancer: a systematic review of evidence for best practices in assessment and management for clinical practice. Ann Oncol. 2014;25(4):791-800.','Johnson JA, Rash JA, Campbell TS, et al. A systematic review and meta-analysis of randomized controlled trials of cognitive behavior therapy for insomnia (CBT-I) in cancer survivors. Sleep Med Rev. 2016;27:20-28.'])}
'''
