# 記事27：歯ぐきが下がる
from parts import *
SLUG = '/gum-recession/'
PFX = 'recess'
CAT = '歯ブラシ・電動歯ブラシ'
TITLE = '歯ぐきが下がるのは年のせい？｜原因と自分でできる予防'
DESC = '歯ぐきが下がるのは、年をとったからではありません。歯周病、無理な矯正、強すぎる歯みがきや歯間ブラシが原因になります。歯周病専門医が、原因と自分でできる予防を解説します。'
DATE = '2026年12月11日'
ISO = '2026-12-11'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','洗面台に、やわらかい毛の歯ブラシと細い歯間ブラシ、小さな鏡が置かれたやさしい光の写真',hero=True)}
{meta(DATE)}
{concl(['歯ぐきは<b>年をとっただけでは下がりません</b>','原因は<b>歯周病・無理な矯正・強すぎるケア</b>です','<b>やさしくみがく</b>ことと、<b>合ったサイズの道具</b>が予防になります'])}

<p>「最近、歯が長くなった気がする」と感じたことはありませんか？</p>
<p>それは、歯ぐきが下がっているサインかもしれません。この記事では、原因と予防を紹介します。</p>

<h2>歯ぐきは、年をとると下がるのですか？</h2>
<p>いいえ。<b>年齢そのものが原因ではありません</b>。</p>
{voice('加齢によって歯ぐきが下がるわけではありません。無理な矯正治療で歯の位置がずれた場合や、歯周病で骨が下がった場合に起きます。また、無理なつまようじや歯間ブラシの使い方で下がる可能性もあります。')}
<p>年齢が上がるほど歯ぐきが下がった人が多く見えるのは、原因にさらされる期間が長くなるためです<sup>[1]</sup>。</p>

<h2>どんな原因がありますか？</h2>
<p>主な原因は、次の3つです。</p>
<div class="cards">
<article class="card"><h3>歯周病</h3><p>歯を支える骨が溶けると、その上の歯ぐきも一緒に下がります。いちばん多い原因です。</p></article>
<article class="card"><h3>無理な矯正</h3><p>歯を骨の外側へ押し出すように動かすと、歯ぐきが薄くなって下がります。</p></article>
<article class="card"><h3>強すぎるケア</h3><p>力を入れすぎた歯みがきや、合わないサイズの歯間ブラシ、つまようじが歯ぐきを傷つけます。</p></article>
</div>
<p>なお、歯みがきの強さと歯ぐきが下がることの関係は、研究でははっきりした結論が出ていません<sup>[2]</sup>。それでも現場では、強すぎるケアで傷んだ歯ぐきをよく見ます。予防として、やさしくみがくことをすすめます。</p>

<h2>歯ぐきが下がると、何が困りますか？</h2>
{f('fig1','明るいテーブルで、冷たい水の入ったグラスを持つ手元を写した写真','歯ぐきが下がると、冷たいものがしみやすくなります。')}
<table class="info"><colgroup><col style="width:34%"><col style="width:66%"></colgroup>
<thead><tr><th>困ること</th><th>理由</th></tr></thead><tbody>
<tr><th scope="row">しみる</th><td>歯の根元が出て、冷たいものの刺激が伝わりやすくなります</td></tr>
<tr><th scope="row">むし歯</th><td>根元は歯の頭よりやわらかく、むし歯になりやすい場所です</td></tr>
<tr><th scope="row">見た目</th><td>歯が長く見え、歯のあいだにすき間ができます</td></tr>
</tbody></table>
<p>しみるときのケアは<a href="/sensitive-teeth-toothpaste/">知覚過敏の歯みがき粉</a>、根元のむし歯の予防は<a href="/fluoride-adults/">大人のフッ素</a>で紹介しています。</p>

<h2>自分でできる予防は？</h2>
<p>ポイントは、<b>やさしく、合った道具で</b>です。</p>
{f('fig2','手のひらに、やわらかい毛の歯ブラシを軽くのせて持っている手元の写真','歯ブラシは、鉛筆を持つように軽く持ちます。')}
{steps([('歯ブラシは軽く持つ','鉛筆を持つように持つと、力が入りすぎません。'),('かたすぎる毛は避ける','ふつうか、やわらかめの毛を選びます。'),('歯間ブラシはサイズを合わせる','きついサイズを無理に入れると、歯ぐきを傷めます。'),('つまようじでつつかない','歯のあいだの掃除は、歯間ブラシかフロスで行います。'),('歯周病の検査を受ける','いちばん多い原因を、早めに見つけて止めます。')])}
<p>歯間ブラシのサイズの選び方は<a href="/interdental-brush/">歯間ブラシの選び方</a>で紹介しています。</p>

{today(['歯ブラシを鉛筆持ちに変えてみる','歯間ブラシがきつくないか確かめる','歯科医院で、歯ぐきの検査を受ける予定を立てる'])}
{consult('歯が長くなった、しみる、歯のあいだのすき間が広がった。こんなときは歯科医院へ。下がった歯ぐきは、歯ぐきを移植して覆う治療で改善できることもあります。')}

{refs(['Cortellini P, Bissada NF. Mucogingival conditions in the natural dentition: Narrative review, case definitions, and diagnostic considerations. J Clin Periodontol. 2018;45 Suppl 20:S190-S198.','Rajapakse PS, McCracken GI, Gwynnett E, et al. Does tooth brushing influence the development and progression of non-inflammatory gingival recession? A systematic review. J Clin Periodontol. 2007;34(12):1046-1061.'])}
'''
