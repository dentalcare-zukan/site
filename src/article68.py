# 記事68：抗がん剤で髪が抜けたら（男性）
from parts import *
SLUG = '/hair-loss-during-chemotherapy/'
PFX = 'hair'
CAT = 'がん治療と口のケア'
TITLE = '抗がん剤で髪が抜けたら｜いつ抜けて、いつ生えるか。男性の帽子えらび'
DESC = '抗がん剤の種類によっては、髪がほぼ全部抜けます。いつから抜けて、いつ生えてくるのか。短く切るタイミング、帽子えらび、リアップは使えるのかを、抗がん剤治療を受けた歯周病専門医がまとめました。'
DATE = '2026年12月17日'
ISO = '2026-12-17'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','白い壁の木のフックに、グレーと紺のやわらかいニット帽がかけられている写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['抜けやすい抗がん剤では、<b>投与から2〜3週間</b>で髪が抜けはじめます','治療が終わると、<b>1〜3か月ほどで</b>また生えてきます','抜けはじめたら<b>短く切り、綿の帽子</b>で頭皮を守ると楽です'])}

<p>抗がん剤を始めると、髪が抜けることがあります。</p>
<p>私も咽頭がんの抗がん剤治療で、髪が抜けました。</p>
<p>この記事では、男性の目線で、抜ける時期と生える時期、帽子えらびをまとめます。</p>

<h2>いつから、どれくらい抜けますか？</h2>
<p>抜け方は、<b>抗がん剤の種類</b>で大きく変わります<sup>[1]</sup>。</p>
<table class="info"><colgroup><col style="width:40%"><col style="width:60%"></colgroup>
<thead><tr><th>薬の例</th><th>抜け方のめやす</th></tr></thead><tbody>
<tr><th scope="row">パクリタキセルなど</th><td>ほぼ全部抜けることが多い</td></tr>
<tr><th scope="row">シスプラチン単独</th><td>抜けないか、少し薄くなる程度</td></tr>
</tbody></table>
<p>抜けやすい薬では、<b>投与から2〜3週間</b>で抜けはじめます。</p>
<p>回数が少なくても、一度始まると、1〜2週間で一気に抜けることがあります。</p>
<p>まゆ毛やひげ、体毛が抜けることもあります。どの薬を使うかは、主治医に確認しておきましょう。</p>
{voice('抗がん剤を始めて2週間あまりで、髪が抜けはじめました。「投与が2回でも、こんなに抜けるの？」と思いました。')}

<h2>抜けはじめたら、どうしますか？</h2>
<p>おすすめは、<b>抜けはじめたら短く切る</b>ことです。</p>
<div class="cards">
<article class="card"><h3>短く切る</h3><p>長い髪がまとまって抜けると、気持ちがしずみます。枕や排水口の掃除も楽になります。</p></article>
<article class="card"><h3>帽子をかぶる</h3><p>頭皮は日ざしや寒さに弱くなります。室内でも、やわらかい帽子があると安心です。</p></article>
<article class="card"><h3>頭皮をやさしく洗う</h3><p>低刺激のシャンプーで、指の腹でやさしく洗います。ドライヤーは弱い温風にします。</p></article>
</div>
<p>首の手術をした人は、美容室でのシャンプーの姿勢に注意が必要です。</p>
<p>あおむけで首をそらす姿勢がつらいときは、前かがみで洗ってもらうよう伝えましょう。</p>
{f('fig1','明るい理容室で、ケープをかけた男性が理容師にバリカンで髪を短く整えてもらっている後ろ姿の写真','抜けはじめたら、短く整えておくと楽です。')}

<h2>帽子は、どう選びますか？</h2>
<p>選ぶポイントは<b>素材・縫い目・サイズ</b>の3つです。</p>
<table class="info"><colgroup><col style="width:30%"><col style="width:70%"></colgroup>
<thead><tr><th>ポイント</th><th>選び方</th></tr></thead><tbody>
<tr><th scope="row">素材</th><td>綿やオーガニックコットン。チクチクしない</td></tr>
<tr><th scope="row">縫い目</th><td>内側の縫い目が少ないもの。頭皮がこすれない</td></tr>
<tr><th scope="row">サイズ</th><td>きつすぎないもの。髪がない分、少し小さめでもよい</td></tr>
</tbody></table>
<p>男性なら、ふだん使いの<b>綿のニット帽</b>がいちばん自然です。</p>
<p>{plink('ニューハッタンの綿ニット帽','https://item.rakuten.co.jp/hoodluck/newhattan-3071/')}は綿100％で、医療用としても使われています。</p>
<p>肌がとても敏感なときは、{plink('縫い目の少ないケア帽子','https://item.rakuten.co.jp/edgecity/110200/')}が安心です。</p>
{voice('髪がかなり抜けてきたとき、帽子をかぶることも考えました。学会に出る予定もあり、人前での見え方は気になりました。')}

<h2>いつ生えてきますか？ リアップは使えますか？</h2>
<p>抗がん剤が終わると、<b>1〜3か月ほどで</b>髪が生えはじめます<sup>[1]</sup>。</p>
<p>最初は細く、くせ毛になることもあります。半年から1年ほどで、元に近い髪に戻っていきます。</p>
<p>発毛薬のミノキシジル（リアップ）は、抗がん剤による脱毛の<b>期間を短くした</b>という研究があります<sup>[2]</sup>。</p>
<p>ただし、治療中に使ってよいかは、薬や体の状態によります。<b>使う前に必ず主治医に相談</b>してください。</p>
{tip('乳がんなどでは、頭を冷やして脱毛を減らす「頭皮冷却」という方法もあります<sup>[3]</sup>。受けられるかどうかは、治療を受ける病院に確認しましょう。','ほかの方法')}
{f('fig2','窓辺の明るい光の中で、ニット帽をかぶった男性が本を読みながら穏やかに過ごしている写真','帽子があると、外出や人と会うときの気持ちが楽になります。')}

<h2>この記事で紹介した商品</h2>
{shop([('NEWHATTAN 綿100％ ニット帽','ふだん使いできる綿のニット帽です。医療用としても使われています。','https://item.rakuten.co.jp/hoodluck/newhattan-3071/'),('オーガニックコットン ケア帽子','縫い目が少なく、敏感な頭皮にもやさしい医療用帽子です。','https://item.rakuten.co.jp/edgecity/110200/')])}

{today(['使う抗がん剤で髪が抜けやすいか、主治医に確認する','綿の帽子を1つ用意しておく','抜けはじめたら、短く切る日を決める'])}
{consult('頭皮が赤くはれる、かゆみや痛みが強い、治療が終わって半年たっても生えてこない。こんなときは、治療を受けた病院か皮膚科に相談してください。')}

{refs(['Freites-Martinez A, Shapiro J, Goldfarb S, et al. Hair disorders in patients with cancer. J Am Acad Dermatol. 2019;80(5):1179-1196.','Duvic M, Lemak NA, Valero V, et al. A randomized trial of minoxidil in chemotherapy-induced alopecia. J Am Acad Dermatol. 1996;35(1):74-78.','Rugo HS, Klein P, Melin SA, et al. Association between use of a scalp cooling device and alopecia after chemotherapy for breast cancer. JAMA. 2017;317(6):606-614.'])}
'''
