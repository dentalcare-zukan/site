# 記事65：放射線治療のあとの歯の治療（顎骨壊死）
from parts import *
SLUG = '/teeth-after-head-neck-radiation/'
PFX = 'orn'
CAT = 'がん治療と口のケア'
TITLE = '放射線治療のあと、歯を抜いても大丈夫？｜あごの骨の壊死（顎骨壊死）を防ぐために'
DESC = '頭や首の放射線治療のあとは、歯を抜いたり入れ歯の傷ができたりすると、あごの骨が壊死することがあります。リスクはいつまで続くのか、どう防ぐのかを、治療を受けた歯周病専門医が解説します。'
DATE = '2026年12月16日'
ISO = '2026-12-16'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','明るい歯科医院の待合室で、窓際のソファに座り問診票を書く中年の男性の写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['放射線が当たったあごの骨は、<b>傷が治りにくくなります</b>','歯を抜くなどの処置で、<b>あごの骨が壊死する</b>ことがあります。リスクは<b>一生続きます</b>','<b>むし歯と歯周病を予防し、歯を抜かずにすむ口</b>を保つことが、いちばんの対策です'])}

<p>頭や首の放射線治療が終わっても、口のケアは終わりではありません。</p>
<p>私も咽頭がんの放射線治療を受け、あごの骨のことがいちばん気になりました。</p>
<p>この記事では、放射線のあとの歯の治療で気をつけることを紹介します。</p>

<h2>顎骨壊死（がっこつえし）とは、何ですか？</h2>
<p>放射線が当たった骨は、<b>血の流れが少なくなり、傷を治す力が弱く</b>なります<sup>[1]</sup>。</p>
<p>そこに歯を抜いた傷などができると、骨が治らず、むき出しのまま死んでしまうことがあります。</p>
<p>これを<b>放射線性顎骨壊死</b>といいます。とくに<b>下あごの奥歯のまわり</b>に起こりやすいです。</p>
<div class="cards">
<article class="card"><h3>起こりやすくなること</h3><p>放射線のあとに歯を抜く、入れ歯で歯ぐきに傷ができる、歯周病が悪化する。</p></article>
<article class="card"><h3>起きたときの症状</h3><p>骨が見える、痛む、うみが出る、においがする。重いと、骨を削る手術が必要になります。</p></article>
</div>
{voice('治療が決まったとき、顎骨壊死がどれくらいの確率で起こるのか、いつまで影響が続くのかを、自分でも調べました。')}

<h2>リスクは、いつまで続きますか？</h2>
<p>放射線による骨の変化は、<b>時間がたっても元に戻りません</b><sup>[1]</sup>。</p>
<p>そのため、顎骨壊死のリスクは<b>何年たっても続きます</b>。治療から5年、10年たってから起こることもあります。</p>
<table class="info"><colgroup><col style="width:40%"><col style="width:60%"></colgroup>
<thead><tr><th>状況</th><th>起こる割合のめやす</th></tr></thead><tbody>
<tr><th scope="row">放射線治療後、全体</th><td>数％ほど<sup>[2]</sup></td></tr>
<tr><th scope="row">放射線治療後に歯を抜いた場合</th><td>約7％<sup>[3]</sup></td></tr>
</tbody></table>
<p>数字だけ見ると、多くはありません。でも、一度起きると治りにくく、食事や生活に大きく影響します。</p>
<p>だからこそ、<b>歯を抜く必要がない口を保つこと</b>が大切です。</p>
{f('fig1','木のテーブルの上に、やわらかい歯ブラシとデンタルフロス、小さなチューブのジェルが並ぶ写真','毎日のケアが、あごの骨を守ることにつながります。')}

<h2>治療の前に、何をしておきますか？</h2>
<p>放射線治療の前に、<b>歯科で口の中をしっかり整えておく</b>ことがすすめられています<sup>[1]</sup>。</p>
<table class="info"><colgroup><col style="width:32%"><col style="width:68%"></colgroup>
<thead><tr><th>準備</th><th>内容</th></tr></thead><tbody>
<tr><th scope="row">抜歯</th><td>残せない歯は、放射線の前に抜いて、治るのを待つ</td></tr>
<tr><th scope="row">むし歯・歯周病</th><td>治療を済ませ、歯石をとっておく</td></tr>
<tr><th scope="row">金属</th><td>放射線が当たる場所の金属の詰め物は、医師と相談して外しておく</td></tr>
<tr><th scope="row">入れ歯</th><td>当たって傷ができる場所がないか、調整しておく</td></tr>
</tbody></table>
{voice('治療前に診てもらったとき、抜かなければいけない歯はありませんでした。放射線が当たる範囲の金属の詰め物は、外してから治療に入りました。')}

<h2>治療のあとは、どうすればいいですか？</h2>
<p>いちばん大切なのは、<b>むし歯と歯周病を予防し続けること</b>です。</p>
<p>放射線のあとは唾液が減るため、むし歯がとても進みやすくなります。</p>
<div class="cards">
<article class="card"><h3>フッ素を毎日使う</h3><p>フッ素の多い歯みがきジェルで、歯を強くします。{plink('チェックアップジェル','https://item.rakuten.co.jp/drugwakuwaku/wakuwaku_01201/')}は泡立ちが少なく、口が乾いていても使いやすいです。</p></article>
<article class="card"><h3>やわらかい歯ブラシ</h3><p>歯ぐきを傷つけないことも大切です。{plink('TePe スペシャルケア','https://item.rakuten.co.jp/iiha/20001099/')}のような、やわらかい歯ブラシを選びます。</p></article>
<article class="card"><h3>定期的に歯科へ</h3><p>3か月に1回など、決まった間隔で歯科に通い、小さいうちに問題を見つけます。</p></article>
</div>
{tip('歯科を受診するときは、必ず「頭や首に放射線治療を受けた」と伝えてください。歯を抜くかどうか、抜くならどうするかの判断が変わります。','受診するときに')}
{f('fig2','歯科医院の明るい診療室で、患者と歯科医が向かい合って話している様子の写真','放射線治療の経験は、どの歯科医院でも必ず伝えましょう。')}

<h2>どうしても歯を抜くときは？</h2>
<p>抜くしかない歯もあります。そのときは、<b>放射線のあとの口に慣れた口腔外科</b>で処置を受けるのが安心です。</p>
<p>以前は、予防のために高気圧酸素療法を行うこともありました。しかし、最近の研究では予防効果ははっきりしていません<sup>[4]</sup>。</p>
<p>処置の方法は、がんの治療をした病院の医師と、歯科医が相談して決めます。</p>

<h2>この記事で紹介した商品</h2>
{shop([('チェックアップジェル ミント','フッ素が多く、泡立ちの少ない歯みがきジェルです。唾液が少ない人のむし歯予防に。','https://item.rakuten.co.jp/drugwakuwaku/wakuwaku_01201/'),('TePe スペシャルケア 歯ブラシ','とても細くやわらかい毛の歯ブラシです。歯ぐきを傷つけにくいです。','https://item.rakuten.co.jp/iiha/20001099/'),('オーラルB スーパーフロス','ブリッジや矯正装置のまわりも通しやすいフロスです。','https://item.rakuten.co.jp/kkpli/oralb-superfloss1/')])}

{today(['フッ素の多い歯みがきジェルを、毎日の歯みがきに使う','歯科を受診するときは、放射線治療を受けたことを必ず伝える','痛みがなくても、決まった間隔で歯科に通う'])}
{consult('放射線が当たった場所の歯ぐきに、骨のような白いものが見える。歯ぐきの傷が2週間以上治らない。うみが出る、においがする。こんなときは、かかりつけの歯科医院と、がんの治療をした病院の両方に相談してください。')}

{refs(['Nadella KR, Kodali RM, Guttikonda LK, Jonnalagadda A. Osteoradionecrosis of the jaws: clinico-therapeutic management: a literature review and update. J Maxillofac Oral Surg. 2015;14(4):891-901.','Owosho AA, Tsai CJ, Lee RS, et al. The prevalence and risk factors associated with osteoradionecrosis of the jaw in oral and oropharyngeal cancer patients treated with intensity-modulated radiation therapy (IMRT): the Memorial Sloan Kettering Cancer Center experience. Oral Oncol. 2017;64:44-51.','Nabil S, Samman N. Incidence and prevention of osteoradionecrosis after dental extraction in irradiated patients: a systematic review. Int J Oral Maxillofac Surg. 2011;40(3):229-243.','Shaw RJ, Butterworth CJ, Silcocks P, et al. HOPON (Hyperbaric Oxygen for the Prevention of Osteoradionecrosis): a randomized controlled trial of hyperbaric oxygen to prevent osteoradionecrosis of the irradiated mandible after dentoalveolar surgery. Int J Radiat Oncol Biol Phys. 2019;104(3):530-539.'])}
'''
