# 記事53：唾液が減った口のむし歯予防（放射線治療のあと）
from parts import *
SLUG = '/radiation-caries/'
PFX = 'rtcar'
CAT = 'がん治療と口のケア'
TITLE = '唾液が減った口は、むし歯が進みやすい｜放射線治療のあとのむし歯予防'
DESC = '頭や首の放射線治療で唾液が減ると、むし歯が早く進みやすくなります。咽頭がんの治療を受けた歯周病専門医が、高濃度フッ素の使い方や、飲み物の注意点を紹介します。'
DATE = '2026年12月15日'
ISO = '2026-12-15'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','白い洗面台に、歯ブラシとジェルのチューブが朝の光の中で並んでいる写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['唾液が減ると、むし歯は<b>早く、思わぬ場所に</b>できます','<b>高濃度のフッ素</b>を、毎日の歯みがきとジェルで使います','甘い飲み物を<b>ちびちび飲まない</b>ことが大切です'])}

<p>放射線治療が終わって、ほっとしたころ。気づくと、歯の根もとが黒くなっている。</p>
<p>唾液が減った口では、こうしたむし歯が起こりやすくなります。</p>
<p>この記事では、咽頭がんの治療を受けた歯周病専門医が、むし歯の防ぎ方を紹介します。</p>

<h2>なぜ、むし歯が進みやすいのですか？</h2>
<p>唾液には、<b>歯を守る働き</b>があるからです。</p>
<div class="cards">
<article class="card"><h3>洗い流す</h3><p>食べかすや糖分を流し、歯に残りにくくします。</p></article>
<article class="card"><h3>酸を中和する</h3><p>むし歯菌がつくる酸を、やわらげます。</p></article>
<article class="card"><h3>歯を修復する</h3><p>溶けかけた歯の表面に、ミネラルを戻します。</p></article>
</div>
<p>放射線で唾液が減ると、この3つが弱くなります。その結果、むし歯が<b>早く、広く</b>進みやすくなります<sup>[1]</sup>。</p>
<p>歯の根もとや、かむ面の先など、ふだんむし歯になりにくい場所にもできるのが特徴です<sup>[2]</sup>。</p>
{voice('治療中、ネバネバの唾液が多いなら、むしろむし歯を防いでくれるのでは、と考えたこともあります。でも研究では、唾液が減った口ではむし歯が増えると報告されています。歯科医師でも、患者になると都合よく考えたくなるものです。')}

<h2>どうやって防げばいいですか？</h2>
<p>いちばん大切なのは、<b>高濃度のフッ素</b>を毎日使うことです<sup>[1]</sup>。</p>
<table class="info"><colgroup><col style="width:32%"><col style="width:68%"></colgroup>
<thead><tr><th>方法</th><th>やり方</th></tr></thead><tbody>
<tr><th scope="row">歯みがき粉</th><td>フッ素1450ppmのものを、1日2回以上使います<sup>[3]</sup></td></tr>
<tr><th scope="row">ゆすぎ方</th><td>みがいたあとは、少量の水で1回だけ軽くゆすぎます<sup>[3]</sup></td></tr>
<tr><th scope="row">フッ素ジェル</th><td>寝る前の歯みがきのあとに、歯にのばしておきます</td></tr>
<tr><th scope="row">歯科でのフッ素</th><td>定期的に、歯科医院で高濃度のフッ素を塗ってもらいます</td></tr>
</tbody></table>
<p>口が荒れている時期は、研磨剤が入っていない{plink('チェックアップ ジェル','https://item.rakuten.co.jp/drugwakuwaku/wakuwaku_01201/')}のようなジェルが使いやすいです。</p>
{f('fig1','夜の洗面所で、歯ブラシに透明なジェルを少しのせている手もとの写真','寝る前のフッ素が、とくに大切です。')}

<h2>飲み物や食べ物で、気をつけることは？</h2>
<p>口が乾くと、何か飲みたくなります。そのとき、<b>何を、どう飲むか</b>が大切です。</p>
<div class="cards">
<article class="card"><h3>さけたい飲み方</h3><p>スポーツドリンクやジュースを、少しずつ長い時間飲む。歯が糖分にさらされ続けます。</p></article>
<article class="card"><h3>おすすめの飲み方</h3><p>ふだんは水かお茶。甘い飲み物は、時間を決めて飲みきります。</p></article>
</div>
<p>唾液を出すには、{plink('キシリトールガム','https://item.rakuten.co.jp/d-fit/hhhh57/')}も役に立ちます。キシリトールは、むし歯菌が酸をつくりにくい甘味料です。</p>
{f('fig2','木のテーブルに、水の入ったグラスと緑茶の湯のみが並んだ写真','ふだん飲むのは、水かお茶がおすすめです。')}

<h2>歯科には、どれくらい通えばいいですか？</h2>
<p>治療のあとしばらくは、<b>1〜3か月ごと</b>を目安に通いましょう。</p>
<p>放射線が当たったあごの骨は、歯を抜くと治りにくくなります<sup>[4]</sup>。だからこそ、<b>むし歯をつくらない</b>ことが、何よりの守りになります。</p>
<p>治療の前の準備は<a href="/before-head-neck-radiation/">頭や首の放射線治療の前に、歯科でしておくこと</a>、口の乾きは<a href="/radiation-dry-mouth/">放射線治療のあとに口が乾くとき</a>で紹介しています。</p>

<h2>この記事で紹介した商品</h2>
{shop([('チェックアップ ジェル ミント（1450ppm）', '高濃度フッ素のジェルです。研磨剤が入っておらず、寝る前の仕上げに使いやすいです。', 'https://item.rakuten.co.jp/drugwakuwaku/wakuwaku_01201/'),('チェックアップ スタンダード', 'フッ素1450ppmの歯みがき粉です。毎日の歯みがきに。', 'https://item.rakuten.co.jp/iiha/22000361/'),('キシリトールガム 歯科専用 ボトル', 'キシリトール100%のガムです。かむことで、唾液が出やすくなります。', 'https://item.rakuten.co.jp/d-fit/hhhh57/')])}

{today(['歯みがき粉を、フッ素1450ppmのものにかえる','寝る前の歯みがきのあとに、フッ素ジェルをのばす','甘い飲み物をちびちび飲むのをやめ、水かお茶にする'])}
{consult('歯がしみる、歯の根もとが黒い・茶色い、歯が欠けた。こんなときは、放射線治療を受けたことを伝えて、早めに歯科医院に相談してください。自己判断で歯を抜いてもらうことはさけましょう。')}

{refs(['Gupta N, Pal M, Rawat S, et al. Radiation-induced dental caries, prevention and treatment - A systematic review. Natl J Maxillofac Surg. 2015;6(2):160-166.','Hong CHL, Napeñas JJ, Hodgson BD, et al. A systematic review of dental disease in patients undergoing cancer therapy. Support Care Cancer. 2010;18(8):1007-1021.','日本口腔衛生学会・日本小児歯科学会・日本歯科保存学会・日本老年歯科医学会. 4学会合同のフッ化物配合歯磨剤の推奨される利用方法. 2023.','Nabil S, Samman N. Incidence and prevention of osteoradionecrosis after dental extraction in irradiated patients: a systematic review. Int J Oral Maxillofac Surg. 2011;40(3):229-243.'])}
'''
