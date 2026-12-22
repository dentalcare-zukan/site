# 記事61：がん治療のあと、体力を戻す運動
from parts import *
SLUG = '/exercise-after-cancer-treatment/'
PFX = 'walk'
CAT = 'がん治療と口のケア'
TITLE = 'がん治療のあと、体力を戻す運動｜治療を終えた歯周病専門医が続けている歩き方'
DESC = 'がんの治療中や治療後は、体力が大きく落ちます。咽頭がんの治療を受けた歯周病専門医が、研究で勧められている運動の量と、心拍数を目安にした歩き方を、体験とともに紹介します。'
DATE = '2026年12月16日'
ISO = '2026-12-16'
MOD = '2026-12-23'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','朝の光の中、緑の多いゆるやかな坂道の遊歩道が続いている風景写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['がん治療のあとの運動は、<b>体力・疲れやすさ・気分</b>の改善につながります','目安は<b>週150分の早歩き</b>と、<b>週2回の筋トレ</b>です','<b>心拍数</b>を見ながら、少しずつ強さを上げていきます'])}

<p>治療が終わったのに、すぐ疲れる。少し歩いただけで、息が上がる。</p>
<p>私も咽頭がんの治療で、体力が大きく落ちました。退院してからは、家の近くを歩くことから始めました。</p>
<p>この記事では、研究で勧められている運動の量と、私が続けている歩き方を紹介します。</p>

<h2>治療のあと、運動していいのですか？</h2>
<p>はい。がんの治療を受けた人も、<b>体を動かすことが勧められています</b><sup>[1]</sup>。</p>
<div class="cards">
<article class="card"><h3>疲れやすさ</h3><p>運動を続けると、がん治療に伴うだるさが軽くなると報告されています<sup>[1]</sup>。</p></article>
<article class="card"><h3>体力</h3><p>歩く力や持久力が戻り、日常の動作が楽になります<sup>[1]</sup>。</p></article>
<article class="card"><h3>気分</h3><p>不安や落ちこみがやわらぎ、睡眠の質もよくなります<sup>[1]</sup>。</p></article>
</div>
<p>ただし、どの程度動いてよいかは、治療の内容や体の状態で変わります。始める前に、主治医に確認しましょう。</p>
{voice('退院したころは、体力が落ちているのがはっきりわかりました。最初は家の近くを歩くことから始めて、少しずつ距離を延ばしました。2時間歩けたときは、体力が戻ってきたと実感しました。')}

<h2>どれくらい運動すればいいですか？</h2>
<p>国際的な指針では、次の量が目安とされています<sup>[1]</sup>。</p>
<table class="info"><colgroup><col style="width:30%"><col style="width:70%"></colgroup>
<thead><tr><th>運動</th><th>目安</th></tr></thead><tbody>
<tr><th scope="row">有酸素運動</th><td>早歩きなどを1回30分、週3回以上（週に合計150分が目標）</td></tr>
<tr><th scope="row">筋トレ</th><td>大きな筋肉を使う運動を、週2回</td></tr>
<tr><th scope="row">座りすぎない</th><td>長く座り続けず、こまめに立って動きます</td></tr>
</tbody></table>
<p>いきなりこの量でなくてかまいません。<b>10分の散歩</b>からでも、少しずつ増やしていけば大丈夫です。</p>
{f('fig1','木のベンチに、ランニングシューズと水の入ったボトル、腕時計型の機器が置かれた写真','歩くときは、水分をしっかり持っていきましょう。')}

<h2>運動の強さは、どう決めますか？</h2>
<p><b>心拍数</b>を目安にすると、強さを調整しやすくなります。</p>
<table class="info"><colgroup><col style="width:34%"><col style="width:66%"></colgroup>
<thead><tr><th>強さ</th><th>目安</th></tr></thead><tbody>
<tr><th scope="row">軽い</th><td>最大心拍数の50〜60%。会話が楽にできる</td></tr>
<tr><th scope="row">中くらい</th><td>最大心拍数の60〜75%。話せるが、少し息がはずむ</td></tr>
<tr><th scope="row">強い</th><td>最大心拍数の75%以上。会話がとぎれとぎれになる</td></tr>
</tbody></table>
<p>最大心拍数は、おおよそ「220－年齢」で計算します。45歳なら175で、その70%は約120拍です。</p>
<p>心拍数は、腕時計型の機器で歩きながら確かめられます。私は{plink('オムロンの腕時計型血圧計','https://item.rakuten.co.jp/life-rhythm/hcr-6900t-m/')}を使っています。</p>
{voice('体力を戻すだけでなく、持久力の指標（VO2max）を上げたいと考えて、心拍数を見ながら坂道のあるコースを歩いています。ただ、走った翌日にのどから少し出血したこともありました。強さは、体の声を聞きながら上げています。')}
{f('fig2','腕時計型の機器をつけた手首のアップ。背景には、ぼんやりと緑の遊歩道が見える写真','心拍数を見ながら歩くと、強さを調整しやすくなります。')}

<h2>気をつけることは？</h2>
<p>治療のあとの体には、<b>注意が必要な場面</b>があります。</p>
<div class="cards">
<article class="card"><h3>水分</h3><p>唾液が少ない人は、のどが乾きやすくなります。水を多めに持って出かけましょう。</p></article>
<article class="card"><h3>体調の悪い日</h3><p>熱がある、だるさが強い、血液検査で白血球が少ない日は、休みましょう。</p></article>
</div>
<p>首の手術を受けた人の肩の運動は、<a href="/neck-shoulder-after-neck-dissection/">首の手術のあとの首・肩のこわばり</a>で紹介しています。</p>

<h2>この記事で紹介した商品</h2>
{shop([('オムロン ウェアラブル血圧計 HeartGuide HCR-6900T-M', '腕時計の形で、血圧と脈拍を測れます。歩きながら体の状態を確かめられます。', 'https://item.rakuten.co.jp/life-rhythm/hcr-6900t-m/'),('ガーミン Forerunner 165', '心拍数を見ながら歩いたり走ったりできる、GPSつきの腕時計です。', 'https://item.rakuten.co.jp/alpen/3854631034/')])}

{today(['主治医に、どのくらい運動してよいかを確認する','10分の散歩から始め、週ごとに少しずつ延ばす','「220－年齢」で最大心拍数を計算し、目安の心拍数を知る'])}
{consult('運動中に胸の痛みや強い息苦しさ、めまいがある。熱が続く、出血がある。こんなときは運動を中止して、主治医に相談してください。')}

{refs(['Campbell KL, Winters-Stone KM, Wiskemann J, et al. Exercise guidelines for cancer survivors: consensus statement from international multidisciplinary roundtable. Med Sci Sports Exerc. 2019;51(11):2375-2390.'])}
'''
