# 記事104：アービタックスの皮膚の乾燥・ぶつぶつ
from parts import *
SLUG = '/cetuximab-skin-dryness-rash/'
PFX = 'erbiskin'
CAT = 'がん治療と口のケア'
TITLE = 'アービタックスで皮膚が乾燥する・ぶつぶつが出る｜いつまで続く？保湿のコツを歯周病専門医が体験からまとめました'
DESC = 'アービタックス（セツキシマブ）は、ニキビのようなぶつぶつや皮膚の乾燥が出やすい薬です。いつごろ出て、いつまで続くのか。治療を受けた歯周病専門医が、保湿と日焼け対策のコツをまとめました。'
DATE = '2026年12月19日'
ISO = '2026-12-19'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','洗面台の横に、白い保湿クリームのチューブと小さなタオルがきれいに並んでいる、やわらかな朝の光の写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['アービタックスでは、<b>ニキビのようなぶつぶつ</b>と<b>皮膚の乾燥</b>がとても多く起こります','ぶつぶつは<b>点滴開始から1〜3週</b>で出やすく、乾燥はそのあとに目立ってきます','<b>保湿・日焼け止め・こすらない</b>の3つを、治療の初日から続けましょう'])}

<p>アービタックス（一般名：セツキシマブ）は、頭や首のがんなどで使われる薬です。</p>
<p>がん細胞の増える合図を止める薬で、<b>皮膚にも同じ合図</b>が使われているため、皮膚の副作用が出やすくなります<sup>[1]</sup>。</p>
{voice('治療中、のどのあたりにぶつぶつができ始めました。これもアービタックスの影響なのか、気になりました。')}

<h2>どんな皮膚の変化が出ますか？</h2>
<p>多くの人に出るのは、次の3つです。どれも<b>薬が効いているサインの一つ</b>とも言われています<sup>[1]</sup>。</p>
<div class="cards">
<article class="card"><h3>ぶつぶつ（ざそう様皮疹）</h3><p>顔・首・胸・背中に、ニキビのような赤いぶつぶつが出ます。</p></article>
<article class="card"><h3>皮膚の乾燥</h3><p>かさかさして、かゆみや、指先のひび割れが出ることがあります。</p></article>
<article class="card"><h3>爪のまわりの炎症</h3><p>爪のわきが赤くはれて、痛むことがあります。</p></article>
</div>
{f('fig1','明るい部屋で、男性が首すじに手のひらで保湿クリームをやさしくなじませている様子の写真','こすらず、手のひらで押さえるようになじませます。')}

<h2>いつ出て、いつまで続きますか？</h2>
<p>症状が出る時期には、おおまかな流れがあります<sup>[1][2]</sup>。</p>
<table class="info"><colgroup><col style="width:30%"><col style="width:70%"></colgroup>
<thead><tr><th>時期</th><th>出やすい変化</th></tr></thead><tbody>
<tr><th scope="row">1〜3週</th><td>ぶつぶつが出始め、2〜3週ごろに強くなりやすい</td></tr>
<tr><th scope="row">1〜2か月</th><td>皮膚の乾燥やかゆみが目立ってくる</td></tr>
<tr><th scope="row">2か月以降</th><td>爪のまわりの炎症や、指先のひび割れが出ることがある</td></tr>
<tr><th scope="row">治療が終わったあと</th><td>多くは数週〜数か月で少しずつ落ち着く</td></tr>
</tbody></table>
<p>表のとおり、<b>ぶつぶつが先、乾燥はあと</b>に来ることが多いです。乾燥は、治療が終わってもしばらく続くことがあります。</p>
{voice('アービタックスの影響はいつまで続くのか。皮膚はいつになったら乾燥しなくなるのか。ずっと気になっていました。')}
<p>落ち着くまでの期間には個人差があります。気になるときは、主治医や皮膚科で相談しましょう。</p>

<h2>毎日のケアは、どうすればいいですか？</h2>
<p>研究では、<b>治療の初日から</b>保湿や日焼け止めを始めると、皮膚の症状が軽くなったと報告されています<sup>[2]</sup>。</p>
{steps([('洗う','ぬるめのお湯と、刺激の少ない洗浄料で、こすらずに洗います。'),('保湿する','お風呂あがりすぐに、顔から体までクリームをぬります。'),('日焼けを防ぐ','外に出るときは、日焼け止めと帽子で日光をさけます。'),('伝える','痛い、うみが出る、眠れないほどかゆいときは、主治医に伝えます。')])}
<p>保湿には、{plink('ヒルマイルドクリーム','https://item.rakuten.co.jp/rakuten24/516975/')}のようなヘパリン類似物質のクリームが使いやすいです。かさかさがひどいところには、{plink('サンホワイトP-1','https://item.rakuten.co.jp/rakuten24/e455691h/')}のような白色ワセリンを重ねると、うるおいを閉じこめられます。</p>
{tip('市販のニキビ用の薬は、皮膚をさらに乾かすことがあります。アービタックスのぶつぶつは、ふつうのニキビとはちがうので、自己判断で使わず、主治医に相談してください。','ニキビ薬に注意')}
{f('fig2','窓辺に置かれた小さな白いクリームのジャーと、たたまれたやわらかいタオル、グラスの水が並ぶ静かな写真','乾燥が強いところは、保湿を重ねます。')}

<h2>疲れやすくなることはありますか？</h2>
<p>アービタックスでは、<b>だるさ・疲れやすさ</b>も比較的よく見られる副作用です。</p>
{voice('アービタックスを点滴したあと、疲れやすくなるのかも気になっていました。')}
<p>だるい日は無理をせず、睡眠をしっかりとりましょう。治療中の体力づくりは、<a href="/hiit-walking-after-cancer-treatment/">がん治療後の体力づくり</a>で紹介しています。</p>

<h2>この記事で紹介した商品</h2>
{shop([('ヒルマイルドクリーム','ヘパリン類似物質の保湿クリーム。顔から体まで使いやすい。','https://item.rakuten.co.jp/rakuten24/516975/'),('サンホワイトP-1','精製度の高い白色ワセリン。乾燥がひどいところに重ねて使う。','https://item.rakuten.co.jp/rakuten24/e455691h/')])}

{today(['お風呂あがりすぐに、顔から体まで保湿する','外に出るときは、日焼け止めと帽子を使う','ぶつぶつの様子を写真で残し、次の診察で見せる'])}
{consult('ぶつぶつが痛い、うみが出る、広がっている、眠れないほどかゆい。こんなときは、次の点滴を待たずに主治医に連絡してください。')}

{refs(['Lacouture ME, Anadkat MJ, Bensadoun RJ, et al. Clinical practice guidelines for the prevention and treatment of EGFR inhibitor-associated dermatologic toxicities. Support Care Cancer. 2011;19(8):1079-1095.','Lacouture ME, Mitchell EP, Piperdi B, et al. Skin toxicity evaluation protocol with panitumumab (STEPP), a phase II, open-label, randomized trial evaluating the impact of a pre-emptive skin treatment regimen on skin toxicities and quality of life in patients with metastatic colorectal cancer. J Clin Oncol. 2010;28(8):1351-1357.'])}
'''
