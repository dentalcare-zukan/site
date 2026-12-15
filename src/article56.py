# 記事56：がん治療中に体重を落とさない栄養のとり方
from parts import *
SLUG = '/keep-weight-during-treatment/'
PFX = 'wkeep'
CAT = 'がん治療と口のケア'
TITLE = 'がん治療中に体重を落とさない栄養のとり方｜治療を受けた歯周病専門医の体験'
DESC = '頭や首のがんの治療中は、食べにくさから体重が減りやすくなります。咽頭がんの治療を受けた歯周病専門医が、体重を落とさないためのカロリーとたんぱく質のとり方を、体験とともに紹介します。'
DATE = '2026年12月16日'
ISO = '2026-12-16'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','明るい木の床に置かれた白い体重計と、そばに置かれたスリッパの写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['治療中は、<b>体重を落とさない</b>ことが大切な目標です','<b>カロリーとたんぱく質</b>を、少ない量でとれる工夫をします','<b>週に1回</b>体重を測り、減り続けるときは早めに相談します'])}

<p>食べられない日が続いて、体重計に乗るたびに数字が減っていく。</p>
<p>私も咽頭がんの治療中、体重がどんどん減りました。</p>
<p>この記事では、体重を落とさないための栄養のとり方を、体験とともに紹介します。</p>

<h2>なぜ、体重を落とさないことが大切なのですか？</h2>
<p>体重、とくに<b>筋肉が減る</b>と、治療を続ける体力が落ちるからです<sup>[1]</sup>。</p>
<div class="cards">
<article class="card"><h3>治療を続ける</h3><p>体重が大きく減ると、治療を予定どおり続けにくくなることがあります<sup>[1]</sup>。</p></article>
<article class="card"><h3>回復の早さ</h3><p>筋肉と体力が残っているほど、治療後の回復も進めやすくなります。</p></article>
</div>
{voice('治療前は71kgありました。抗がん剤が始まって、すぐに67kg台になりました。その後、のどの痛みと唾液の少なさで食べられなくなり、体重はさらに落ちていきました。')}

<h2>どれくらい食べればいいですか？</h2>
<p>ヨーロッパの栄養学会の指針では、次の量が目安とされています<sup>[1]</sup>。</p>
<table class="info"><colgroup><col style="width:34%"><col style="width:66%"></colgroup>
<thead><tr><th>栄養</th><th>1日の目安</th></tr></thead><tbody>
<tr><th scope="row">カロリー</th><td>体重1kgあたり25〜30kcal（60kgの人で1,500〜1,800kcal）</td></tr>
<tr><th scope="row">たんぱく質</th><td>体重1kgあたり1g以上、できれば1.5g（60kgの人で60〜90g）</td></tr>
</tbody></table>
<p>ただ、必要な量は、体の状態や治療で変わります。自分の目安は、主治医や管理栄養士に聞いておきましょう。</p>
{f('fig1','木のテーブルに、プロテインを溶かしたグラスとシェイカーが置かれた写真','たんぱく質は、飲み物でもとれます。')}

<h2>少ない量で、どうやってとりますか？</h2>
<p>食べられる量が少ない時期は、<b>1口あたりの栄養</b>を増やします。</p>
<table class="info"><colgroup><col style="width:32%"><col style="width:68%"></colgroup>
<thead><tr><th>工夫</th><th>やり方</th></tr></thead><tbody>
<tr><th scope="row">栄養補助飲料</th><td>少ない量で、カロリーとたんぱく質がまとめてとれます</td></tr>
<tr><th scope="row">プロテイン</th><td>牛乳や栄養補助飲料に溶かすと、たんぱく質を足せます</td></tr>
<tr><th scope="row">油を足す</th><td>スープやおかゆに、MCTオイルなどを小さじ1杯足すと、カロリーが増えます</td></tr>
<tr><th scope="row">回数を分ける</th><td>1日3食にこだわらず、少しずつ5〜6回に分けます</td></tr>
</tbody></table>
<p>栄養補助飲料は{plink('メイバランス Mini','https://item.rakuten.co.jp/rakuten24/4902705042278/')}、プロテインは{plink('ザバス ホエイプロテイン100','https://item.rakuten.co.jp/rakuten24/e535922h/')}を使っていました。MCTオイルは、{plink('日清 MCTオイル','https://item.rakuten.co.jp/rakuten24/4902380211761/')}のように、味やにおいのないものが混ぜやすいです。</p>
{voice('あまり食べられなかった時期は、メイバランスとアーモンドミルク、ホエイプロテインだけは続けていました。1日2杯分ほどでしたが、それでも栄養を切らさないようにしていました。')}
{f('fig2','白い器のポタージュスープに、小さなスプーンで透明な油をたらしている手もとの写真','スープに油を少し足すだけで、カロリーが増えます。')}

<h2>どんなときに相談すればいいですか？</h2>
<p><b>体重が減り続けている</b>ときは、早めに主治医に相談しましょう<sup>[1]</sup>。</p>
<p>食べられない時期が長く続くときは、鼻や胃から栄養を入れる方法を考えることもあります。早めに相談するほど、選べる方法が増えます。</p>
<p>食べやすい食事の形は<a href="/eating-when-swallowing-hurts/">のどが痛い・飲みこみにくい時期の食事</a>、味がしないときは<a href="/taste-recovery/">味覚はいつ戻る？</a>で紹介しています。</p>

<h2>この記事で紹介した商品</h2>
{shop([('明治 メイバランス Mini アソート', '125mlで200kcal、たんぱく質7.5gがとれる栄養補助飲料です。8種類の味のセット。', 'https://item.rakuten.co.jp/rakuten24/4902705042278/'),('ザバス ホエイプロテイン100', '牛乳由来のたんぱく質です。牛乳や栄養補助飲料に溶かして、たんぱく質を足せます。', 'https://item.rakuten.co.jp/rakuten24/e535922h/'),('日清 MCTオイルHC', '味やにおいのない油です。スープやおかゆに足して、カロリーを増やせます。', 'https://item.rakuten.co.jp/rakuten24/4902380211761/')])}

{today(['週に1回、同じ時間に体重を測って記録する','栄養補助飲料とプロテインを、家に用意しておく','スープやおかゆに、油を小さじ1杯足す'])}
{consult('体重が1か月で5%以上減った、食事が半分以下しかとれない日が続く、水分もとれない。こんなときは、がんの主治医や管理栄養士に相談してください。')}

{refs(['Arends J, Bachmann P, Baracos V, et al. ESPEN guidelines on nutrition in cancer patients. Clin Nutr. 2017;36(1):11-48.','Talwar B, Donnelly R, Skelly R, Donaldson M. Nutritional management in head and neck cancer: United Kingdom National Multidisciplinary Guidelines. J Laryngol Otol. 2016;130(S2):S32-S40.'])}
'''
