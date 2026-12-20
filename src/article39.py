# 記事39：キシリトールガムは効く？
from parts import *
SLUG = '/xylitol-gum/'
PFX = 'xyl'
CAT = '歯みがき粉・洗口液'
TITLE = 'キシリトールガムは効く？｜大切なのは「かむこと」と「長く口に残ること」'
DESC = 'キシリトールガムは、むし歯予防に役立ちます。市販の30%ほどのガムでも効果があり、歯科向けの100%のガムでは初期むし歯が止まった報告もあります。歯周病専門医が、選び方とかみ方を紹介します。'
DATE = '2026年12月14日'
ISO = '2026-12-14'
MOD = '2026-12-21'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','白い陶器の器に盛られた白い粒ガムと、白樺の小枝と緑の葉が置かれた写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['キシリトールガムは、<b>むし歯予防に役立ちます</b>','歯科向けの<b>キシリトール100%</b>のガムでは、初期むし歯が止まった報告もあります','大切なのは、<b>よくかむこと</b>と、<b>長く口に残る形でとること</b>です'])}

<p>「{plink('キシリトールガム','https://item.rakuten.co.jp/d-fit/hhhh57/')}って、本当に効くの？」。よく聞かれる質問です。</p>
<p>この記事では、キシリトールガムの効果と、選び方・かみ方を紹介します。</p>

<h2>キシリトールガムは、効きますか？</h2>
<p><b>効果があります。</b>市販のガムでも、むし歯予防に役立ちます。</p>
{voice('キシリトールガムは有効です。一般に市販されているものは、キシリトールが30%くらいしか入っていません。それでも、むし歯予防に効果があります。')}
<p>キシリトールは、白樺などからとれる甘味料です。むし歯菌は、キシリトールから酸をつくれません。</p>
{f('fig1','白い幹が並ぶ初夏の白樺の森に、緑の葉のあいだから木漏れ日が差し込む写真','キシリトールは、白樺などからとれる甘味料です。')}

<h2>100%のガムは、何が違いますか？</h2>
<p>甘味料が<b>キシリトールだけ</b>のガムです。歯科医院などで売られています。</p>
{voice('歯科で販売している100%のキシリトールガムは、むし歯予防に加えて、初期むし歯が治ったという報告もあります。')}
<div class="cards">
<article class="card"><h3>むし歯が減った</h3><p>中米の子どもの研究では、キシリトールガムをかんだ群で、むし歯が大きく減りました<sup>[1]</sup>。</p></article>
<article class="card"><h3>初期むし歯が止まった</h3><p>キシリトールガムを続けた子どもで、進みかけたむし歯が硬くなり、止まった例が報告されました<sup>[2]</sup>。</p></article>
</div>
<p>ただし、ガムだけでむし歯が治るわけではありません。歯みがきと定期検診が土台です。</p>

<h2>どう選んで、どうかめばいいですか？</h2>
<p><b>量と回数</b>が大切です。1日に少しでは、効果が出にくいとされています<sup>[3]</sup>。</p>
<div class="cards">
<article class="card"><h3>1日 約7g以上</h3><p>1日に約7g以上で、むし歯菌が減りました。約3.4gでは、はっきりした差がありませんでした<sup>[3]</sup>。</p></article>
<article class="card"><h3>1日3回以上</h3><p>研究では、1日に数回に分けてかんでいました<sup>[3]</sup>。食後にかむ習慣にすると続けやすいです。</p></article>
</div>
{voice('どちらにしても、かむことが重要です。そして、長く口の中に残るガムという形でとることが大切です。')}
<table class="info"><colgroup><col style="width:34%"><col style="width:66%"></colgroup>
<thead><tr><th>ポイント</th><th>くわしく</th></tr></thead><tbody>
<tr><th scope="row">選び方</th><td>甘味料がキシリトールだけのものが理想です。市販品は、砂糖が入っていないものを選びます</td></tr>
<tr><th scope="row">タイミング</th><td>食後や間食のあとにかみます</td></tr>
<tr><th scope="row">かみ方</th><td>すぐ捨てず、しばらくかみ続けます。唾液も増えます</td></tr>
<tr><th scope="row">注意</th><td>一度にたくさんとると、おなかがゆるくなることがあります</td></tr>
</tbody></table>
{f('fig2','カフェのテーブルに、食べ終えた白い皿とフォーク、白いボトル入りのガムが置かれた写真','食後に1〜2粒。習慣にすると続きます。')}
<p>子どもの使い方は、<a href="/kids-finishing-brushing/">子どもの仕上げみがきは何歳まで？</a>でも紹介しています。</p>

<h2>専門医は、ガムをかんでいますか？</h2>
{voice('私は毎日かんでいます。むし歯予防の意味もありますし、がんの放射線治療で口が乾くようになったので、唾液を出すためにかんでいます。')}
{voice('患者さんには、商品はなんでもいいので、キシリトールガムをすすめています。歯科医院専売品はキシリトール100%なので、そのぶん効果が高く、おすすめです。')}
<h2>この記事で紹介した商品</h2>
{shop([('キシリトールガム 歯科専用 ボトル', '甘味料がキシリトール100%の、歯科専用ガムです。食後に1〜2粒かみます。', 'https://item.rakuten.co.jp/d-fit/hhhh57/')])}

{today(['今のガムの成分表示で、キシリトールの量を確かめる','食後に1〜2粒、しばらくかむ','歯みがきと、定期検診も続ける'])}
{consult('歯が白くにごっている、茶色い部分がある、冷たいものがしみる。こんなときは、ガムで様子を見ずに、歯科医院に相談してください。')}

{refs(['Mäkinen KK, Bennett CA, Hujoel PP, et al. Xylitol chewing gums and caries rates: a 40-month cohort study. J Dent Res. 1995;74(12):1904-1913.','Mäkinen KK, Mäkinen PL, Pape HR Jr, et al. Stabilisation of rampant caries: polyol gums and arrest of dentine caries in two long-term cohort studies in young subjects. Int Dent J. 1995;45(1 Suppl 1):93-107.','Milgrom P, Ly KA, Roberts MC, Rothen M, Mueller G, Yamaguchi DK. Mutans streptococci dose response to xylitol chewing gum. J Dent Res. 2006;85(2):177-181.'])}
'''
