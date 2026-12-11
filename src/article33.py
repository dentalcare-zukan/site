# 記事33：インプラント周囲炎
from parts import *
SLUG = '/peri-implantitis/'
PFX = 'periimp'
CAT = '歯間ブラシ・フロス'
TITLE = 'インプラント周囲炎とは？｜血が出る段階なら、まだ戻せる'
DESC = 'インプラントにも、歯周病に似た病気があります。初めは歯ぐきの炎症だけで、この段階ならお手入れで戻せることがわかっています。歯周病専門医が、早めに気づくサインと、自分でできる予防を紹介します。'
DATE = '2026年12月13日'
ISO = '2026-12-13'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','朝の洗面台で、鏡の前に立った大人がやわらかく笑いながら歯ブラシを手に持っている、明るい雰囲気の写真',hero=True)}
{meta(DATE)}
{concl(['インプラントにも、<b>歯周病に似た病気</b>があります','初めの<b>「歯ぐきの炎症だけ」の段階なら、お手入れで戻せます</b>','毎日のお手入れと<b>定期的なチェック</b>が、いちばんの予防です'])}

<p>「インプラントはむし歯にならないから安心」と思っていませんか？</p>
<p>たしかに、インプラントはむし歯になりません。でも、まわりの歯ぐきと骨は病気になります。この記事では、その病気と予防法を紹介します。</p>

<h2>インプラント周囲炎とは、どんな病気ですか？</h2>
<p>インプラントのまわりに細菌がたまり、<b>歯ぐきや骨に炎症が起きる病気</b>です。</p>
<p>大きく<b>2つの段階</b>があります<sup>[1]</sup>。</p>
<table class="info"><colgroup><col style="width:34%"><col style="width:66%"></colgroup>
<thead><tr><th>段階</th><th>どんな状態か</th></tr></thead><tbody>
<tr><th scope="row">インプラント周囲粘膜炎</th><td>歯ぐきだけが腫れたり、血が出たりする。骨はまだ溶けていない</td></tr>
<tr><th scope="row">インプラント周囲炎</th><td>炎症が骨まで広がり、インプラントを支える骨が溶けていく</td></tr>
</tbody></table>
<p>研究をまとめた分析では、インプラントをした人のおよそ<b>4割</b>に粘膜炎、<b>2割</b>に周囲炎があると推定されています<sup>[2]</sup>。めずらしい病気ではありません。</p>

<h2>早めに気づくサインはありますか？</h2>
<p>いちばんのサインは、<b>歯みがきのときの出血</b>です。</p>
{f('fig1','白い洗面ボウルの縁に、小さなヘッドの歯ブラシとワンタフトブラシが並べて置かれた静かな写真','インプラントのまわりは、小さなブラシでていねいにみがきます。')}
<div class="box tip"><p class="tip-h">こんなサインがあったら要注意</p><ul>
<li>{CHK}<span>インプラントのまわりを歯みがきすると血が出る</span></li>
<li>{CHK}<span>まわりの歯ぐきが赤い、腫れている</span></li>
<li>{CHK}<span>押すと膿のようなものが出る、においがする</span></li>
<li>{CHK}<span>歯ぐきが下がって、金属の部分が見えてきた</span></li>
</ul></div>
<p>インプラントは神経がないので、痛みが出にくいです。痛くなくても、サインがあれば早めに受診しましょう。</p>

<h2>本当に「戻せる」のですか？</h2>
<p>はい。<b>粘膜炎の段階なら、戻せる</b>ことがわかっています。</p>
<p>研究では、お手入れをやめるとインプラントのまわりにも炎症が起きました。汚れを取り除けば、この炎症はおさまっていくとされています<sup>[1]</sup>。</p>
<p>一方、骨まで溶けた周囲炎になると、手術が必要になることもあります。<b>「血が出る段階」で止める</b>ことが大切です。</p>
<p>定期的なケアの差も大きいです。5年間の研究では、定期的にケアを受けなかった人の約44%が周囲炎になりました。受けた人は約18%でした<sup>[3]</sup>。</p>

<h2>まわりの歯ぐきも、関係ありますか？</h2>
<p>歯周病専門医は、<b>インプラントのまわりの「かたい歯ぐき」</b>を大切にしています。</p>
{voice('インプラントのまわりには、角化歯肉（動かない、かたい歯ぐき）があったほうが良いと考えています。かたい歯ぐきがあると、歯ブラシを当てても痛くなりにくく、お手入れがしやすくなるからです。')}
<p>かたい歯ぐきが足りないと、汚れがたまりやすく、炎症が起きやすいという研究のまとめがあります<sup>[4]</sup>。</p>
<p>ただし、別の新しいまとめでは「はっきりした差とまでは言えない」という結果もあります<sup>[5]</sup>。研究ではまだ結論が出ていません。それでも、現場では「お手入れしやすい環境をつくること」を大切にしています。</p>
{f('fig2','洗面台の前で、大人が手鏡を持ち、口元を確かめるように見ている明るい写真','鏡で、インプラントのまわりの歯ぐきの色を見るのも、よいセルフチェックです。')}

<h2>自分でできる予防は？</h2>
{steps([('小さなブラシを足す','ワンタフトブラシや歯間ブラシで、インプラントの根元をみがきます。'),('力を入れすぎない','軽く当てて、細かく動かします。歯ぐきを傷つけないためです。'),('定期的にチェックを受ける','自分では見えない歯ぐきの中を、歯科医院で確かめてもらいます。'),('たばこを控える','たばこは、インプラント周囲炎のリスクも高めます。')])}
<p>道具の選び方は<a href="/implant-care/">インプラントのお手入れ道具</a>、通う間隔の考え方は<a href="/can-periodontitis-be-cured/">歯周病は治る？</a>で紹介しています。</p>

{today(['鏡で、インプラントのまわりの歯ぐきの色を見てみる','インプラントの根元を、ワンタフトブラシでやさしくみがく','インプラントを入れた医院で、次の検診がいつか確かめる'])}
{consult('インプラントのまわりから血が出る日が3日以上続く。腫れや膿、においがある。インプラントがぐらつく気がする。こんなときは、痛みがなくても早めに歯科医院を受診してください。')}

{refs(['Berglundh T, Armitage G, Araujo MG, et al. Peri-implant diseases and conditions: consensus report of workgroup 4 of the 2017 World Workshop on the Classification of Periodontal and Peri-Implant Diseases and Conditions. J Clin Periodontol. 2018;45 Suppl 20:S286-S291.','Derks J, Tomasi C. Peri-implant health and disease. A systematic review of current epidemiology. J Clin Periodontol. 2015;42 Suppl 16:S158-S171.','Costa FO, Takenaka-Martinez S, Cota LO, et al. Peri-implant disease in subjects with and without preventive maintenance: a 5-year follow-up. J Clin Periodontol. 2012;39(2):173-181.','Lin GH, Chan HL, Wang HL. The significance of keratinized mucosa on implant health: a systematic review. J Periodontol. 2013;84(12):1755-1767.','Ravidà A, Arena C, Tattan M, et al. The role of keratinized mucosa width as a risk factor for peri-implant disease: a systematic review, meta-analysis, and trial sequential analysis. Clin Implant Dent Relat Res. 2022;24(3):287-300.'])}
'''
