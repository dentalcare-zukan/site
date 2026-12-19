# 記事108：半夏瀉心湯（はんげしゃしんとう）と口内炎
from parts import *
SLUG = '/hangeshashinto-mouth-sores/'
PFX = 'hange'
CAT = 'がん治療と口のケア'
TITLE = '半夏瀉心湯は口内炎に効く？まずいときの工夫｜がん治療を受けた歯周病専門医がまとめました'
DESC = '半夏瀉心湯（はんげしゃしんとう）は、抗がん剤や放射線による口内炎に使われることがある漢方薬です。どんな研究があるのか、まずくて続けられないときはどうするか。治療中に使った歯周病専門医がまとめました。'
DATE = '2026年12月19日'
ISO = '2026-12-19'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','木のトレーの上に、白い湯のみと小さな薬包、氷の入ったグラスが並んでいる静かな写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['半夏瀉心湯は、がん治療による<b>口内炎</b>に使われることがある漢方薬です','口内炎が<b>早く治った・軽くすんだ</b>という研究があります','とても<b>苦い</b>ので、続けられないときは主治医に相談しましょう'])}

<p>半夏瀉心湯（はんげしゃしんとう）は、もともと胃腸の不調に使われる漢方薬です。</p>
<p>日本では、抗がん剤や放射線でできる<b>口内炎</b>に使われることがあります。</p>
{voice('治療が始まる前に、半夏瀉心湯は本当に効果があるのか、調べました。')}

<h2>半夏瀉心湯は、口内炎に効きますか？</h2>
<p>効果を調べた研究があります。どちらも、日本で行われたものです。</p>
<div class="cards">
<article class="card"><h3>抗がん剤の口内炎</h3><p>大腸がんの抗がん剤治療で、口内炎が早く治る傾向が見られました<sup>[1]</sup>。</p></article>
<article class="card"><h3>放射線と抗がん剤</h3><p>頭や首のがんの治療で、重い口内炎がへり、治療を最後まで続けやすくなったと報告されています<sup>[2]</sup>。</p></article>
</div>
<p>ただし、どちらも人数が少ない研究です。<b>誰にでも効く</b>とまでは言えません。</p>
{f('fig1','明るい窓辺のテーブルで、男性が小さなコップの液体を口にふくんでいる横顔の写真','口の中にしばらくふくんでから、はき出す使い方もあります。')}

<h2>なぜ、口内炎に効くと考えられているのですか？</h2>
<p>口内炎の痛みには、<b>プロスタグランジン</b>という炎症の物質が関わっています。</p>
<p>半夏瀉心湯の生薬（オウゴン・オウレン）には、この物質をへらす働きがあると考えられています<sup>[3]</sup>。そのため、口にふくんで粘膜に直接ふれさせる使い方が試されています。</p>
<table class="info"><colgroup><col style="width:30%"><col style="width:70%"></colgroup>
<thead><tr><th>使い方</th><th>やり方</th></tr></thead><tbody>
<tr><th scope="row">うがい</th><td>お湯にとかし、口にふくんでからはき出す</td></tr>
<tr><th scope="row">飲む</th><td>お湯にとかして飲む。胃腸の不調にも</td></tr>
</tbody></table>
<p>表は一般的な使い方です。どちらで使うかは、<b>主治医や薬剤師の指示</b>にしたがってください。</p>

<h2>まずくて続けられないときは？</h2>
<p>半夏瀉心湯は、<b>とても苦い</b>漢方薬です。治療中で口がびんかんなときは、なおさらつらく感じます。</p>
{voice('半夏瀉心湯が、まずすぎて、もう無理でした。')}
{steps([('冷やす','冷たくすると、苦みを感じにくくなります。'),('口にふくむ時間を短くする','長くふくむのがつらいときは、短い時間で何回かに分けます。'),('あとで口をゆすぐ','使ったあとに水で口をゆすぎ、苦みを残さないようにします。'),('主治医に伝える','続けられないことを伝えると、ほかの方法を一緒に考えてもらえます。')])}
{tip('無理をして続けると、食事や気分にも影響します。続けられないときは、自分で判断してやめる前に、主治医に相談してください。','がまんしすぎない')}
{f('fig2','病室のベッドに腰かけたパジャマの男性が、看護師と向き合って話している写真','続けられないことは、遠慮せずに伝えましょう。')}

<h2>市販でも買えますか？</h2>
<p>半夏瀉心湯は、{plink('ツムラ漢方 半夏瀉心湯エキス顆粒','https://item.rakuten.co.jp/tsuruha/10118026/')}のように、ドラッグストアでも買えます。</p>
<p>ただし、がんの治療中は、<b>ほかの薬との飲み合わせ</b>があります。使う前に、必ず主治医か薬剤師に確認してください。</p>
<p>口内炎のふだんのケアは、<a href="/mouth-ulcer/">口内炎のセルフケア</a>で紹介しています。</p>

<h2>この記事で紹介した商品</h2>
{shop([('ツムラ漢方 半夏瀉心湯エキス顆粒','ドラッグストアで買える半夏瀉心湯。がん治療中は、使う前に主治医に確認を。','https://item.rakuten.co.jp/tsuruha/10118026/')])}

{today(['口内炎ができたら、いつから、どこにできたかをメモする','半夏瀉心湯を使うかどうか、主治医に相談する','苦くて続けられないときは、がまんせずに伝える'])}
{consult('口内炎が痛くて食事や水分がとれない、熱がある。こんなときは、次の診察を待たずに主治医に連絡してください。')}

{refs(['Matsuda C, Munemoto Y, Mishima H, et al. Double-blind, placebo-controlled, randomized phase II study of TJ-14 (Hangeshashinto) for infusional fluorinated-pyrimidine-based colorectal cancer chemotherapy-induced oral mucositis. Cancer Chemother Pharmacol. 2015;76(1):97-103.','Yamashita T, Araki K, Tomifuji M, et al. A traditional Japanese medicine—Hangeshashinto (TJ-14)—alleviates chemoradiation-induced mucositis and improves rates of treatment completion. Support Care Cancer. 2015;23(1):29-35.','Kono T, Kaneko A, Matsumoto C, et al. Multitargeted effects of hangeshashinto for treatment of chemotherapy-induced oral mucositis on inducible prostaglandin E2 production in human oral keratinocytes. Integr Cancer Ther. 2014;13(5):435-445.'])}
'''
