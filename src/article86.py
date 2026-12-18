# 記事86：がん治療後の体力回復とHIITウォーキング
from parts import *
SLUG = '/hiit-walking-after-cancer-treatment/'
PFX = 'hiit'
CAT = 'がん治療と口のケア'
TITLE = 'がん治療で落ちた体力と筋肉を戻す｜ミトコンドリアのためにHIITウォーキングを始めた歯周病専門医の記録'
DESC = 'がん治療のあと、体重が落ち、血圧が下がり、少し歩くと息が上がる。そんな状態から体力を戻すために、歯周病専門医がHIITウォーキング（インターバル速歩）を始めました。ミトコンドリアと心肺機能を高める理由と、安全な始め方をまとめます。'
DATE = '2026年12月18日'
ISO = '2026-12-18'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','朝の公園の並木道を、スポーツウェアの男性がうしろ姿で早歩きしている写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['がん治療のあとは、<b>筋肉・心肺機能・ミトコンドリア</b>がまとめて落ちています','<b>速歩き3分＋ゆっくり3分</b>をくり返すHIITウォーキングなら、走らずに鍛えられます','始める前に<b>主治医に相談</b>し、立ちくらみがある日は休みましょう'])}

<p>治療が終わっても、体はすぐには戻りません。少し歩くと息が上がり、疲れが抜けない。</p>
<p>私もそうでした。体重が落ち、血圧が下がり、体力は明らかに落ちていました。</p>
<p>この記事では、体力を戻すために始めた<b>HIITウォーキング</b>を、理由とともに紹介します。</p>

<h2>治療で、体はどれくらい変わりましたか？</h2>
{voice('BMIは、2か月で24.1から21.2まで減りました。治療前の血圧は116／72でしたが、治療後は安静時で84／62、心拍数は82。立ちくらみもありました。')}
<table class="info"><colgroup><col style="width:34%"><col style="width:33%"><col style="width:33%"></colgroup>
<thead><tr><th>項目</th><th>治療前</th><th>治療後</th></tr></thead><tbody>
<tr><th scope="row">BMI</th><td>24.1</td><td>21.2</td></tr>
<tr><th scope="row">血圧</th><td>116／72</td><td>84／62</td></tr>
<tr><th scope="row">心拍数</th><td>―</td><td>82</td></tr>
</tbody></table>
<p>体重が減るとき、落ちているのは脂肪だけではありません。<b>筋肉</b>も一緒に減ります。</p>
<p>足の筋肉は、血液を心臓へ押し戻すポンプです。ここが弱ると、血圧が下がり、心臓は回数でおぎなおうとして心拍数が上がります。</p>
<p>体重の落とし方を少なくする工夫は、<a href="/keep-weight-during-treatment/">治療中に体重を落とさない栄養のとり方</a>で紹介しています。</p>

<h2>なぜ、ミトコンドリアに注目したのですか？</h2>
<p>ミトコンドリアは、細胞の中で<b>エネルギーをつくる工場</b>です。筋肉の細胞には、とくにたくさんあります。</p>
<p>動かない時期が続くと、筋肉の量と一緒に、この工場も減っていきます。疲れやすさの一因です。</p>
{voice('ミトコンドリアを元気にする、心肺機能を高める、筋肉量を増やす。この3つを満たす1日のスケジュールを作りたいと考えました。')}
<div class="cards">
<article class="card"><h3>ミトコンドリア</h3><p>短い時間でも、きつめの運動をはさむと増えやすいことが分かっています<sup>[1]</sup>。</p></article>
<article class="card"><h3>心肺機能</h3><p>息が上がる強さの運動で、心臓と肺の力が上がります。</p></article>
<article class="card"><h3>筋肉量</h3><p>たんぱく質をとるだけでは増えません。筋肉に負荷をかけることが必要です。</p></article>
</div>
{f('fig1','ウォーキングを終えた男性の手首にスマートウォッチが見え、ベンチで水を飲んでひと休みしている手元の写真','腕時計型の端末で、心拍数や歩いた距離を記録しています。')}

<h2>VO2maxは、どれくらいでしたか？</h2>
<p>VO2max（最大酸素摂取量）は、体がどれだけ酸素を使えるかを表す数字です。<b>持久力の目安</b>になります。</p>
{voice('ウォーキングを続けていましたが、Apple WatchのVO2maxはいつも平均より下で、32くらいでした。ある日は、2時間で約8.7km歩きました。')}
<p>ただ歩くだけでは、VO2maxはなかなか上がりません。体が楽なペースに慣れてしまうからです。</p>
<p>そこで取り入れたのが、<b>強弱をつけて歩く</b>HIITウォーキングです。</p>

<h2>HIITウォーキングは、どうやりますか？</h2>
<p>HIITは「高強度インターバルトレーニング」の略です。きつい運動と楽な運動を交互にくり返します。</p>
<p>走る必要はありません。日本で研究された<b>インターバル速歩</b>なら、歩くだけでできます<sup>[2]</sup>。</p>
{steps([('ゆっくり3分','会話ができるくらいのペースで歩きます。'),('速歩き3分','少し息が上がり、会話がしにくいくらいの速さで歩きます。'),('5回くり返す','ゆっくりと速歩きを交互に5セット。合計30分ほどです。'),('週4日を目安に','毎日でなくて大丈夫です。疲れが残る日は休みます。')])}
<p>この研究では、5か月続けた中高年の人で、<b>体力と脚の筋力が上がり、血圧も下がりました</b><sup>[2]</sup>。</p>
{tip('治療のあとの運動は、必ず主治医に相談してから始めてください。めまい、立ちくらみ、胸の痛み、息苦しさがある日は休みます。血圧が低い人は、急に止まらず、ゆっくり歩いてクールダウンしましょう。','始める前に')}

<h2>筋肉を戻すには、何を組み合わせますか？</h2>
<p>歩くだけでは、太ももやお尻の筋肉は戻りにくいです。<b>スクワット</b>のような筋トレを組み合わせます。</p>
<p>そして、運動のあとに<b>たんぱく質</b>をとります。私は、食べられない時期から{plink('ザバス ホエイプロテイン100','https://item.rakuten.co.jp/rakuten24/e535922h/')}を続けていました。</p>
<p>体の変化は、体重だけでなく筋肉量で見るのがおすすめです。{plink('Withings Body Comp','https://item.rakuten.co.jp/trend-tech/3700546708541/')}のような体組成計なら、iPhoneのヘルスケアアプリにも記録できます。</p>
{f('fig2','明るいリビングで、男性がいすをそばに置いて、腕を前にのばしてゆっくりスクワットをしている写真','ふらつくときは、いすにつかまって行いましょう。')}
<p>がん治療中・治療後の運動は、国際的な指針でもすすめられています<sup>[3]</sup>。体力は、少しずつですが戻っていきます。</p>

<h2>この記事で紹介した商品</h2>
{shop([('Withings Body Comp','体重だけでなく、筋肉量や体脂肪も測れる体組成計。iPhoneと連携できます。','https://item.rakuten.co.jp/trend-tech/3700546708541/'),('ザバス ホエイプロテイン100','運動のあとのたんぱく質に。食べられない時期の栄養の足しにも。','https://item.rakuten.co.jp/rakuten24/e535922h/')])}

{today(['主治医に、運動を始めてよいか聞いてみる','今日は「ゆっくり3分＋少し速く3分」を1回だけ試す','体重と一緒に、筋肉量も記録してみる'])}
{consult('立ちくらみが続く、歩くと胸が苦しい、体重が減り続けている。こんなときは運動を休み、がんの主治医に相談してください。')}

{refs(['Little JP, Safdar A, Wilkin GP, Tarnopolsky MA, Gibala MJ. A practical model of low-volume high-intensity interval training induces mitochondrial biogenesis in human skeletal muscle: potential mechanisms. J Physiol. 2010;588(6):1011-1022.','Nemoto K, Gen-no H, Masuki S, Okazaki K, Nose H. Effects of high-intensity interval walking training on physical fitness and blood pressure in middle-aged and older people. Mayo Clin Proc. 2007;82(7):803-811.','Campbell KL, Winters-Stone KM, Wiskemann J, et al. Exercise Guidelines for Cancer Survivors: Consensus Statement from International Multidisciplinary Roundtable. Med Sci Sports Exerc. 2019;51(11):2375-2390.'])}
'''
