# 記事14：子どもの仕上げみがき
from parts import *
SLUG = '/kids-finishing-brushing/'
PFX = 'kids'
CAT = '歯ブラシ・電動歯ブラシ'
TITLE = '子どもの仕上げみがきは何歳まで？｜歯周病専門医は「10歳まで」'
DESC = '子どもの仕上げみがきは何歳まで続けるかを歯周病専門医が解説。10歳までが目安、できれば小学生のあいだ。中学生でむし歯が増える理由と、キシリトールガムの使い方も紹介します。'
DATE = '2026年12月9日'
ISO = '2026-12-09'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','明るいリビングのテーブルに、子ども用の小さな歯ブラシと、仕上げみがき用の柄の長い歯ブラシが並んでいる写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['仕上げみがきは<b>10歳まで</b>が目安です','できれば<b>小学生のあいだ</b>は続けます','中学生からは<b>飲み物</b>と<b>キシリトールガム</b>に気をつけます'])}

<p>「仕上げみがきって、いつまでやればいいの？」。保護者の方からよく聞かれる質問です。</p>
<p>この記事では、わたしの考える目安と、そのあとに気をつけたいことを紹介します。</p>

<h2>仕上げみがきは、何歳までやればいいですか？</h2>
<p>わたしは<b>10歳まで</b>をお勧めしています。できれば、小学生のあいだは続けてください。</p>
{f('fig1','保護者のひざに子どもの頭をのせ、仕上げ用の歯ブラシを持った手元を上から見下ろしたイラスト','子どもの頭をひざにのせると、奥歯までよく見えます。')}
<p>小学生のあいだは、乳歯から大人の歯に生えかわる時期です。生えたばかりの大人の歯は、まだやわらかく、むし歯になりやすいのです。</p>
<p>生えかけの歯は、背が低くてみがきにくい場所です。<a href="/one-tuft-brush/">ワンタフトブラシ</a>を使うと、仕上げみがきがしやすくなります。</p>
{voice('仕上げみがきは10歳までを勧めています。できれば小学生のあいだは続けてほしいです。自分でみがけているように見えても、奥歯の溝や歯の根元は残っていることが多いんですよ。')}

<h2>中学生になると、何が変わりますか？</h2>
<p>中学生になると、むし歯が急に増えることがあります。原因の1つが<b>飲み物</b>です。</p>
<table class="info"><colgroup><col style="width:36%"><col style="width:64%"></colgroup>
<thead><tr><th>変わること</th><th>むし歯への影響</th></tr></thead><tbody>
<tr><th scope="row">部活が始まる</th><td>スポーツドリンクをちびちび飲む</td></tr>
<tr><th scope="row">おこづかい</th><td>炭酸ジュースを自分で買って飲む</td></tr>
<tr><th scope="row">仕上げみがき</th><td>親がみがかなくなる</td></tr>
</tbody></table>
<p>スポーツドリンクや炭酸ジュースには、糖分がたくさん入っています。少しずつ何度も飲むと、口の中が酸性の時間が長くなり、むし歯が進みやすくなります。</p>

<h2>中学生からは、どうすればいいですか？</h2>
<p>おすすめは、<b>{plink('キシリトールガム','https://item.rakuten.co.jp/d-fit/hhhh57/')}</b>をふだんから噛む習慣です。</p>
{f('fig2','学校のかばんの横に、スポーツドリンクのボトルとキシリトールガムのボトルケースが並んでいるイラスト。文字やロゴはなし','部活のかばんに、キシリトールガムを1つ入れておくのもおすすめです。')}
<p>キシリトールは、むし歯の原因になる酸をつくりにくい甘味料です。ガムを噛むと、だ液も増えます。</p>
<p>北欧では、キシリトールの研究が昔から行われてきました。代表的な3つを、コラムで紹介します。</p>
<div class="box tip"><p class="tip-h">コラム：北欧のキシリトール研究</p><p>フィンランドとスウェーデンで行われた、よく知られている研究です。</p></div>
<div class="cards" style="grid-template-columns:1fr">
<article class="card"><h3>フィンランド：砂糖をキシリトールに</h3><p>食事の砂糖を、2年間ほぼすべてキシリトールに替えた研究です。砂糖のグループはむし歯が平均7.2面増えました。キシリトールのグループは、ほぼ増えませんでした<sup>[1]</sup>。</p></article>
<article class="card"><h3>フィンランド：お母さんがガム</h3><p>むし歯菌の多いお母さんが、出産後にキシリトールガムを噛み続けました。その子どもは5歳の時点で、むし歯が約70％少なかったと報告されています<sup>[2]</sup>。</p></article>
<article class="card"><h3>スウェーデン：小学生がガム</h3><p>7〜12歳の子どもが1日3回ガムを噛みました。4週間でむし歯菌の割合が約3分の1減りました。ただし、やめて6か月後には元に戻っていました<sup>[3]</sup>。</p></article>
</div>
<p>3つの研究からわかるのは、<b>続ければ効果が期待できる</b>こと、そして<b>やめると元に戻る</b>ことです。ふだんから噛む習慣にすることが大切です。</p>
<p>一方で、フィンランドの研究は砂糖そのものを減らした研究です。ガムを足すだけで同じ効果が出るとはかぎりません。研究をまとめた分析では、ガムの効果ははっきりしないという結論もあります<sup>[4]</sup>。「完全に防ぐ」ものではなく、「少し抵抗できる」と考えてください。</p>
{voice('中学生になったら、キシリトールガムを買い与えて、ふだんから噛ませるようにしています。それだけでも、少しは抵抗できます。')}

<h2>仕上げみがきの道具は？</h2>
<div class="cards">
<article class="card"><h3>仕上げ用歯ブラシ</h3><p>柄が長く、ヘッドが小さいものです。保護者が持ちやすく、奥歯まで届きます。</p></article>
<article class="card"><h3>子ども用フロス</h3><p>持ち手つきのY字型が使いやすいです。歯と歯が接するところのむし歯を防ぎます。</p></article>
<article class="card"><h3>フッ素入り歯みがき粉</h3><p>年齢に合った濃さのフッ素を使います<sup>[5]</sup>。6歳以上は大人と同じ濃さです。</p></article>
</div>
{steps([('ひざに頭をのせる','明るい場所で、子どもの頭をひざにのせて、上からのぞきこみます。'),('奥歯の溝からみがく','むし歯になりやすい奥歯の溝を、いちばん先にみがきます。'),('フロスを通す','歯と歯が接しているところに、1日1回フロスを通します。'),('ほめて終わる','嫌がらずに続けられるよう、最後はほめて終わりにします。')])}

<h2>この記事で紹介した商品</h2>
{shop([('キシリトールガム 歯科専用 ボトル', '歯科専用のキシリトール100%ガムです。食後に1〜2粒かみます。', 'https://item.rakuten.co.jp/d-fit/hhhh57/'), ('チェックアップ kodomo', '子ども用の歯みがき粉です。泡立ちが少なく、口に残しやすいタイプです。', 'https://item.rakuten.co.jp/officekanna/kodomo3set-eraberu/')])}

{today(['子どもが10歳までなら、今夜から仕上げみがきを続ける','部活が始まったら、スポーツドリンクのだらだら飲みに気をつける','キシリトールガムを常備しておく'])}
{consult('歯に白いにごりや茶色い点がある、冷たいものでしみると言う、歯ぐきが腫れている。こんなときは、早めに歯科医院で見てもらいましょう。定期健診で、フッ素の塗布やシーラントも相談できます。')}

{refs(['Scheinin A, Mäkinen KK, Ylitalo K. Turku sugar studies. V. Final report on the effect of sucrose, fructose and xylitol diets on the caries incidence in man. Acta Odontol Scand. 1976;34(4):179-216.','Isokangas P, Söderling E, Pienihäkkinen K, Alanen P. Occurrence of dental decay in children after maternal consumption of xylitol chewing gum, a follow-up from 0 to 5 years of age. J Dent Res. 2000;79(11):1885-1889.','Lif Holgerson P, Sjöström I, Stecksén-Blicks C, Twetman S. Dental plaque formation and salivary mutans streptococci in schoolchildren after use of xylitol-containing chewing gum. Int J Paediatr Dent. 2007;17(2):79-85.','Riley P, Moore D, Ahmed F, Sharif MO, Worthington HV. Xylitol-containing products for preventing dental caries in children and adults. Cochrane Database Syst Rev. 2015;(3):CD010743.','日本口腔衛生学会, 日本小児歯科学会, 日本歯科保存学会, 日本老年歯科医学会. 4学会合同のフッ化物配合歯磨剤の推奨される利用方法. 2023.'])}
'''
