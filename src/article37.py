# 記事37：インプラント周囲炎のサイン
from parts import *
SLUG = '/peri-implantitis-signs/'
PFX = 'periimp'
CAT = '歯間ブラシ・フロス'
TITLE = 'インプラント周囲炎のサイン｜最初は「みがいたときの出血」'
DESC = 'インプラント周囲炎の最初のサインは、歯みがきのときの出血です。この段階はインプラント周囲粘膜炎と呼ばれます。歯周病専門医が、自分で気づけるサインと、気づいたときにすることを紹介します。'
DATE = '2026年12月14日'
ISO = '2026-12-14'
MOD = '2026-12-21'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','明るい洗面所で、木の取っ手の丸い手鏡を持つ人の手元の写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['最初のサインは、<b>歯みがきのときの出血</b>や、<b>ブラシが少し赤くなる</b>ことです','この段階は<b>インプラント周囲粘膜炎</b>。歯でいう歯肉炎の状態です','気づいたら、<b>よくみがいて様子を見つつ、早めに歯科医院へ</b>行きましょう'])}

<p>インプラントは、むし歯にはなりません。でも、まわりの歯ぐきや骨は病気になります。</p>
<p>この記事では、インプラント周囲炎の最初のサインと、気づいたときにすることを紹介します。</p>

<h2>最初のサインは、何ですか？</h2>
<p><b>歯みがきのときの出血</b>です。ブラシの毛先が少し赤くなることもあります。</p>
{voice('歯みがきをしたときに出血があったり、ブラシが少し赤かったりした場合は、天然の歯でいうところの歯肉炎の状態です。これを、インプラント周囲粘膜炎と言います。')}
<table class="info"><colgroup><col style="width:34%"><col style="width:66%"></colgroup>
<thead><tr><th>サイン</th><th>確かめ方</th></tr></thead><tbody>
<tr><th scope="row">出血</th><td>みがいたあと、ブラシの毛先や泡が赤くないか</td></tr>
<tr><th scope="row">腫れ・赤み</th><td>インプラントのまわりの歯ぐきが、ほかより赤くふくらんでいないか</td></tr>
<tr><th scope="row">においや味</th><td>インプラントのあたりから、いやなにおいや味がしないか</td></tr>
<tr><th scope="row">膿・ゆれ</th><td>押すと膿が出る、上の歯がゆれる。進んだサインです</td></tr>
</tbody></table>
<p>上の2つは、早い段階のサインです。下の2つは、進んでいる可能性があります。</p>
{f('fig1','淡い水色の布の上に、白いガーゼと綿棒、小さなステンレスの皿が並んだ写真','鏡でインプラントのまわりの歯ぐきの色も見てみましょう。')}

<h2>粘膜炎と周囲炎は、何が違いますか？</h2>
<p><b>骨が減っているかどうか</b>が、いちばんの違いです<sup>[1]</sup>。</p>
<div class="cards">
<article class="card"><h3>インプラント周囲粘膜炎</h3><p>歯ぐきだけに炎症があり、骨は減っていません。きちんと手入れすれば、元に戻ることが多いです<sup>[3]</sup>。</p></article>
<article class="card"><h3>インプラント周囲炎</h3><p>炎症が進み、インプラントを支える骨が減っています。治療が必要です。</p></article>
</div>
<p>どちらも、めずらしい病気ではありません<sup>[2]</sup>。</p>
<div class="cards">
<article class="card"><h3>周囲粘膜炎</h3><p>インプラントを入れた人の<b>約43%</b>に見られました<sup>[2]</sup>。</p></article>
<article class="card"><h3>周囲炎</h3><p>インプラントを入れた人の<b>約22%</b>に見られました<sup>[2]</sup>。</p></article>
</div>
<p>粘膜炎のうちに気づけば、周囲炎に進むのを防ぎやすくなります。だから、最初のサインが大切です。</p>

<h2>気づいたら、どうすればいいですか？</h2>
<p><b>よくみがきながら、早めに歯科医院へ</b>行きましょう。</p>
{voice('出血があった場合は、とにかくよくみがいて様子を見てください。そして、なるべく早めに歯科医院を受診しましょう。')}
<table class="info"><colgroup><col style="width:34%"><col style="width:66%"></colgroup>
<thead><tr><th>やること</th><th>くわしく</th></tr></thead><tbody>
<tr><th scope="row">よくみがく</th><td>出血しても、やさしくみがき続けます。インプラントと歯ぐきの境目をていねいに</td></tr>
<tr><th scope="row">細い道具を使う</th><td>{plink('ワンタフトブラシ','https://item.rakuten.co.jp/iiha/20000030/')}やフロスで、歯ブラシが届きにくいところをみがきます</td></tr>
<tr><th scope="row">早めに受診</th><td>インプラントを入れた歯科医院か、かかりつけに相談します</td></tr>
</tbody></table>
<p>血が出ると、みがくのが怖くなります。でも、みがかないと汚れが残り、炎症が続きます。</p>
{f('fig2','明るい歯科医院の待合室の窓辺に、木のベンチと大きな観葉植物が置かれた写真','出血に気づいたら、早めの受診が近道です。')}
<p>インプラントの寿命については、<a href="/implant-longevity/">インプラントは何年もつ？</a>で紹介しています。道具の選び方は<a href="/implant-care/">インプラントのお手入れ道具</a>をごらんください。</p>

<h2>専門医が、いちばん伝えたいことは？</h2>
{voice('インプラント周囲炎は、歯周病よりも進行が早く、炎症の範囲も大きくなりやすい傾向があります。とにかく早く受診して、治療を始めることが大切です。')}
{voice('歯ぐきからの出血は見逃しやすいですが、わかりやすいサインです。歯科医院で検査すればすぐにわかるので、定期的に受診してください。かかりつけ、とくに歯周病を専門にみている歯科医院で診てもらうのが大切です。')}
<h2>この記事で紹介した商品</h2>
{shop([('プラウト ワンタフトブラシ', '先が山型のワンタフトブラシです。インプラントと歯ぐきの境目に届きます。', 'https://item.rakuten.co.jp/iiha/20000030/'), ('オーラルケア フロアフロス', '歯科医院専売のフロスです。細い繊維が汚れをからめ取ります。', 'https://item.rakuten.co.jp/d-fit/pppp25/')])}

{today(['みがいたあと、ブラシの毛先が赤くないか見る','鏡で、インプラントのまわりの歯ぐきの色を確かめる','出血があれば、歯科医院の予約を入れる'])}
{consult('みがくと血が出る、歯ぐきが腫れている、膿が出る、上の歯がゆれる。どれか1つでもあれば、早めに歯科医院で見てもらってください。')}

{refs(['Berglundh T, Armitage G, Araujo MG, et al. Peri-implant diseases and conditions: consensus report of workgroup 4 of the 2017 World Workshop on the Classification of Periodontal and Peri-Implant Diseases and Conditions. J Clin Periodontol. 2018;45 Suppl 20:S286-S291.','Derks J, Tomasi C. Peri-implant health and disease. A systematic review of current epidemiology. J Clin Periodontol. 2015;42 Suppl 16:S158-S171.','Salvi GE, Aglietta M, Eick S, Sculean A, Lang NP, Ramseier CA. Reversibility of experimental peri-implant mucositis compared with experimental gingivitis in humans. Clin Oral Implants Res. 2012;23(2):182-190.'])}
'''
