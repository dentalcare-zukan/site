# 記事51：頭や首の放射線治療の前に、歯科でしておくこと
from parts import *
SLUG = '/before-head-neck-radiation/'
PFX = 'hnrt'
CAT = 'がん治療と口のケア'
TITLE = '頭や首の放射線治療の前に、歯科でしておくこと｜治療を受けた歯周病専門医の体験'
DESC = '頭や首のがんで放射線治療を受ける前に、歯科で口の中を整えておくことが大切です。咽頭がんの治療を受けた歯周病専門医が、自分の体験とともに、やっておきたいことを紹介します。'
DATE = '2026年12月15日'
ISO = '2026-12-15'
MOD = '2026-12-23'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','朝の光が差す歯科医院の診察室に、だれも座っていない診療台がある静かな写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['放射線治療が<b>始まる前に</b>、歯科を受診しましょう','照射の範囲に入る<b>金属の詰め物</b>は、外して置きかえます','治療中も治療のあとも、<b>口のケアと歯科通い</b>を続けます'])}

<p>のどや首のがんで、放射線治療をすすめられた。そのとき、歯のことまで考える余裕はないかもしれません。</p>
<p>私は歯周病専門医です。そして、自分も咽頭がんで放射線治療を受けました。</p>
<p>この記事では、治療の前に歯科でしておきたいことを、体験とともに紹介します。</p>

<h2>なぜ、治療の前に歯科なのですか？</h2>
<p>放射線は、がんだけでなく、<b>口のまわりにも影響する</b>からです<sup>[1]</sup>。</p>
<div class="cards">
<article class="card"><h3>あごの骨</h3><p>放射線が当たった骨は、傷が治りにくくなります。治療のあとに歯を抜くと、骨が死んでしまうことがあります<sup>[2]</sup>。</p></article>
<article class="card"><h3>むし歯</h3><p>唾液をつくる場所が傷つき、唾液が減ります。むし歯が早く進みやすくなります<sup>[1]</sup>。</p></article>
<article class="card"><h3>口内炎</h3><p>口やのどの粘膜が、やけどのように荒れます。食べることや話すことがつらくなります<sup>[3]</sup>。</p></article>
</div>
<p>あごの骨の問題は、治療が終わったあとも長く続きます<sup>[2]</sup>。だからこそ、<b>治療の前</b>に口を整えておくことが大切です。</p>
{voice('私は、抜かなければならない歯がありませんでした。それでも、治療前に口の中を整える大切さは、自分が患者になって強く感じました。')}

<h2>治療の前に、何をしておけばいいですか？</h2>
<p>歯科で、<b>口の中を一度すべて点検</b>してもらいます<sup>[1]</sup>。</p>
<table class="info"><colgroup><col style="width:34%"><col style="width:66%"></colgroup>
<thead><tr><th>点検すること</th><th>くわしく</th></tr></thead><tbody>
<tr><th scope="row">抜く歯</th><td>治せない歯や、ぐらぐらの歯がないかを見ます。抜く場合は、治療開始の2週間以上前が目安です<sup>[2]</sup></td></tr>
<tr><th scope="row">むし歯</th><td>治せるむし歯は、先に治しておきます</td></tr>
<tr><th scope="row">歯周病</th><td>歯石をとり、歯ぐきの炎症を落ち着かせます</td></tr>
<tr><th scope="row">金属の詰め物</th><td>照射の範囲に入るかを、主治医と歯科で確認します</td></tr>
<tr><th scope="row">入れ歯</th><td>粘膜を傷つけないか、合っているかを見ます</td></tr>
</tbody></table>
<p>がんの治療をする病院から歯科に依頼があると、保険で口の管理を受けられる仕組みもあります。「周術期等口腔機能管理」と呼ばれます。主治医に、歯科の受診について聞いてみましょう。</p>
{f('fig1','木のトレーに、白い歯ブラシとフロスと小さな手鏡が並んだ明るい写真','治療の前に、口の中を一度すべて点検してもらいます。')}

<h2>金属の詰め物は、外したほうがいいですか？</h2>
<p>金属に放射線が当たると、<b>はね返った放射線</b>で、近くの粘膜が荒れやすくなります<sup>[4]</sup>。</p>
<p>歯周病専門医は、照射の範囲に入る金属は<b>外して置きかえる</b>ことをすすめます。</p>
<div class="cards">
<article class="card"><h3>置きかえる材料</h3><p>グラスアイオノマー（歯科用のセメント）や、保険のCADインレー（白い樹脂の詰め物）にします。</p></article>
<article class="card"><h3>さけたい材料</h3><p>金や銀の金属だけでなく、<b>ジルコニア</b>も放射線をはね返しやすい材料です。</p></article>
</div>
<p>研究では、粘膜と金属のあいだにすき間をつくる器具で、影響を減らせたという報告もあります<sup>[4]</sup>。ただ、歯周病専門医は、原因になる金属そのものを外すほうが確実だと考えています。</p>
<p>照射の範囲や時期は人によって違います。主治医、放射線科の医師、歯科医師で相談して決めましょう。</p>
{voice('私は、金属の詰め物で放射線がはね返るのがいやでした。そこで治療の前に、下の奥歯の金の詰め物を左右とも外し、グラスアイオノマーや保険のCADインレーにかえました。ジルコニアも放射線をはね返すので、選びませんでした。ただ、歯と歯のあいだに食べ物が詰まりやすくなりました。詰め物をかえたら、フロスや歯間ブラシでのケアが欠かせません。')}

<h2>治療中と治療のあとは、どうケアしますか？</h2>
<p>治療中は、口が荒れて歯みがきがつらくなります。<b>やさしく、でも毎日</b>続けることが大切です<sup>[3]</sup>。</p>
<table class="info"><colgroup><col style="width:30%"><col style="width:70%"></colgroup>
<thead><tr><th>時期</th><th>ケア</th></tr></thead><tbody>
<tr><th scope="row">治療中</th><td>やわらかい歯ブラシでみがき、塩水などでやさしくうがいをします<sup>[3]</sup></td></tr>
<tr><th scope="row">治療後</th><td>高濃度のフッ素でむし歯を防ぎ、乾いた口を保湿します</td></tr>
<tr><th scope="row">ずっと</th><td>歯科で定期的に診てもらい、歯を抜かずにすむ口を保ちます</td></tr>
</tbody></table>
<p>治療のあとの口の乾きは、<a href="/radiation-dry-mouth/">放射線治療のあとに口が乾くとき</a>で紹介しています。むし歯の予防は、<a href="/radiation-caries/">唾液が減った口のむし歯予防</a>をご覧ください。</p>
{f('fig2','木の机に、開いたノートとペン、白いカップが置かれた落ち着いた写真','治療の予定が決まったら、歯科の予定も一緒に立てましょう。')}

<h2>この記事で紹介した商品</h2>
{shop([('チェックアップ ジェル ミント（1450ppm）', '高濃度フッ素のジェルです。研磨剤が入っていないので、口が荒れやすい時期にも使いやすいです。', 'https://item.rakuten.co.jp/kelly-s/10003287a/'),('フロアフロス', '歯と歯のあいだの汚れをとるフロスです。詰め物をかえたあと、食べ物が詰まりやすいときに。', 'https://item.rakuten.co.jp/d-fit/pppp25/')])}

{today(['放射線治療をすすめられたら、すぐに歯科の予約をとる','主治医に、歯科の受診と金属の詰め物について聞く','やわらかい歯ブラシとフッ素のジェルを用意する'])}
{consult('放射線治療の予定がある、治療のあとに歯がしみる・欠けた、歯ぐきが腫れた。こんなときは、自己判断で歯を抜かずに、がんの治療をしたことを伝えて歯科医院に相談してください。')}

{refs(['Jawad H, Hodson NA, Nixon PJ. A review of dental treatment of head and neck cancer patients, before, during and after radiotherapy: part 1. Br Dent J. 2015;218(2):65-68.','Nabil S, Samman N. Incidence and prevention of osteoradionecrosis after dental extraction in irradiated patients: a systematic review. Int J Oral Maxillofac Surg. 2011;40(3):229-243.','Elad S, Cheng KKF, Lalla RV, et al. MASCC/ISOO clinical practice guidelines for the management of mucositis secondary to cancer therapy. Cancer. 2020;126(19):4423-4431.','Reitemeier B, Reitemeier G, Schmidt A, et al. Evaluation of a device for attenuation of electron release from dental restorations in a therapeutic radiation field. J Prosthet Dent. 2002;87(3):323-327.'])}
'''
