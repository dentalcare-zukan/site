# 記事32：ドライマウス（口が乾く）
from parts import *
SLUG = '/dry-mouth/'
PFX = 'dry'
CAT = '舌・入れ歯・マウスピース'
TITLE = '口が乾く（ドライマウス）｜まず口呼吸を確かめる。原因別のセルフケア'
DESC = '口が乾く原因は、口呼吸、薬、病気、がんの治療などさまざまです。歯周病専門医が、まず確かめたいことと、自分でできるケアを紹介します。'
DATE = '2026年12月12日'
ISO = '2026-12-12'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','夜のベッドサイドで、加湿器から白い蒸気がやわらかく立ちのぼる写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['口の乾きは、まず<b>口呼吸</b>をしていないかを確かめましょう','<b>病気や薬、がんの治療</b>で乾くこともあります','こまめな水分と<b>よくかむこと</b>で、唾液を助けます'])}

<p>朝起きると、口の中がカラカラ。話していると、口がねばつく。</p>
<p>この記事では、口が乾く原因と、自分でできるケアを紹介します。</p>

<h2>口が乾くのは、なぜですか？</h2>
<p><b>唾液が減る</b>か、<b>口の水分が逃げる</b>ことで起こります<sup>[1]</sup>。</p>
<div class="cards">
<article class="card"><h3>口呼吸</h3><p>口を開けて息をすると、口の中の水分が逃げてしまいます。</p></article>
<article class="card"><h3>薬の副作用</h3><p>血圧の薬や、気持ちを落ち着ける薬などで、唾液が減ることがあります。</p></article>
<article class="card"><h3>病気</h3><p>シェーグレン症候群や糖尿病などで、口が乾きやすくなります。</p></article>
<article class="card"><h3>がんの治療</h3><p>頭や首への放射線治療で、唾液をつくる場所が傷つくことがあります。</p></article>
</div>
<p>唾液には、汚れを流し、細菌をおさえる働きがあります。唾液が減ると、むし歯や歯周病、口臭が起こりやすくなります。</p>

<h2>まず、何を確かめればいいですか？</h2>
<p>歯周病専門医は、<b>口呼吸をしていないか</b>から確かめます。</p>
{voice('口が乾く人は、まず口呼吸をしていないかを探るところから始めるといいと思います。口呼吸が原因なら、改善しやすい可能性があります。')}
<table class="info"><colgroup><col style="width:40%"><col style="width:60%"></colgroup>
<thead><tr><th>口呼吸のサイン</th><th>確かめ方</th></tr></thead><tbody>
<tr><th scope="row">朝、のどが痛い</th><td>起きたときに、のどや口がカラカラになっていないか</td></tr>
<tr><th scope="row">いびき</th><td>家族に、いびきや口が開いていると言われないか</td></tr>
<tr><th scope="row">唇が乾く</th><td>唇がよく荒れたり、ひび割れたりしないか</td></tr>
<tr><th scope="row">口がぽかんと開く</th><td>テレビやスマホを見ているとき、口が開いていないか</td></tr>
</tbody></table>
<p>あてはまるものが多いほど、口呼吸の可能性があります。鼻づまりがあるときは、耳鼻科で相談しましょう。</p>
{f('fig1','木のテーブルに、水の入ったグラスとガムのボトルが並んだ明るい写真','こまめな水分と、よくかむことが基本です。')}

<h2>病気や治療で、乾くこともありますか？</h2>
<p>あります。<b>シェーグレン症候群</b>は、目や口が乾く病気です<sup>[2]</sup>。</p>
<p>頭や首のがんで<b>放射線治療</b>を受けると、唾液をつくる場所が影響を受けます<sup>[3]</sup>。</p>
{voice('私も、咽頭がんの治療で放射線治療を受けました。放射線治療では、唾液腺の中でも、さらさらした唾液をつくる部分が影響を受けやすいです。ねばねばした唾液が多くなるので、粘ついて、口が乾いているように感じるかもしれません。')}
<div class="cards">
<article class="card"><h3>さらさらの唾液</h3><p>水分が多く、汚れを洗い流します。放射線の影響を受けやすいです。</p></article>
<article class="card"><h3>ねばねばの唾液</h3><p>粘りがあり、口の中を守ります。治療後は、こちらが多く感じられます。</p></article>
</div>
<p>病気や治療が原因のときは、自己判断で薬をやめないでください。主治医と歯科医院の両方に相談しましょう。</p>

<h2>自分でできるケアは？</h2>
<p>口呼吸を減らし、<b>唾液を出しやすくする</b>ことが中心です。</p>
<table class="info"><colgroup><col style="width:34%"><col style="width:66%"></colgroup>
<thead><tr><th>ケア</th><th>やり方</th></tr></thead><tbody>
<tr><th scope="row">鼻で息をする</th><td>気づいたときに口を閉じ、鼻で息をするようにします</td></tr>
<tr><th scope="row">水分をとる</th><td>少しずつ、こまめに水を飲みます。甘い飲み物はさけます</td></tr>
<tr><th scope="row">よくかむ</th><td>食事をよくかむ、{plink('キシリトールガム','https://item.rakuten.co.jp/d-fit/hhhh57/')}をかむと、唾液が出やすくなります</td></tr>
<tr><th scope="row">部屋を加湿する</th><td>とくに寝るときは、加湿器で部屋の乾燥を防ぎます</td></tr>
</tbody></table>
<p>レモンや梅干しなど、すっぱいものを思い浮かべるだけでも、唾液は出やすくなります。</p>
{f('fig2','水のボトルと、半分に切ったレモンが置かれたさわやかな写真','すっぱいものも、唾液を出す助けになります。')}
<p>口の乾きは、口臭の原因にもなります。くわしくは<a href="/bad-breath/">口臭の原因とセルフチェック</a>で紹介しています。</p>

<h2>この記事で紹介した商品</h2>
{shop([('キシリトールガム 歯科専用 ボトル', '歯科専用のキシリトール100%ガムです。かむことで唾液が出やすくなります。', 'https://item.rakuten.co.jp/d-fit/hhhh57/')])}

{today(['朝起きたとき、口やのどが乾いていないか確かめる','気づいたら口を閉じて、鼻で息をする','寝室に加湿器を置く'])}
{consult('口の乾きが続く、食べ物が飲みこみにくい、舌がひりひりする、目も乾く。こんなときは歯科医院に相談してください。飲んでいる薬があるときは、お薬手帳を持っていきましょう。')}

{refs(['Villa A, Connell CL, Abati S. Diagnosis and management of xerostomia and hyposalivation. Ther Clin Risk Manag. 2015;11:45-51.','難病情報センター. シェーグレン症候群（指定難病53）.','Jensen SB, Pedersen AML, Vissink A, et al. A systematic review of salivary gland hypofunction and xerostomia induced by cancer therapies: prevalence, severity and impact on quality of life. Support Care Cancer. 2010;18(8):1039-1060.'])}
'''
