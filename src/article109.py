# 記事109：亜鉛サプリと味覚
from parts import *
SLUG = '/zinc-taste-supplement/'
PFX = 'zinc'
CAT = 'がん治療と口のケア'
TITLE = '味覚障害に亜鉛サプリは効く？どれくらい飲む？｜がん治療で味を失った歯周病専門医が調べました'
DESC = '亜鉛は味覚に関わるミネラルです。がん治療による味覚障害に亜鉛サプリは効くのか、どれくらい飲めばいいのか、とりすぎの注意点は。治療で味を失った歯周病専門医が、研究と自分の体験からまとめました。'
DATE = '2026年12月19日'
ISO = '2026-12-19'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','白いテーブルの上に、小さなサプリメントのボトルとカプセル、牡蠣や豆の料理が並んでいる明るい写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['亜鉛は、<b>味を感じる細胞</b>が生まれ変わるのに使われるミネラルです','がん治療による味覚障害に<b>亜鉛サプリが効くかは、研究で結果が分かれています</b>','飲むなら<b>とりすぎに注意</b>し、主治医に相談してからにしましょう'])}

<p>放射線や抗がん剤の治療で、味がわからなくなることがあります。</p>
<p>「亜鉛をとれば味が戻る」と聞いて、サプリを考える人も多いと思います。</p>
{voice('治療中、甘みや塩味はほとんど感じませんでした。うま味だけは、なんとかわかる状態でした。')}

<h2>亜鉛は、味覚とどう関係しますか？</h2>
<p>舌には、味を感じる<b>味細胞</b>があります。味細胞は、およそ10日ほどで生まれ変わります。</p>
<div class="cards">
<article class="card"><h3>味細胞をつくる</h3><p>亜鉛は、細胞が生まれ変わるときに使われます。</p></article>
<article class="card"><h3>足りないと</h3><p>亜鉛が足りないと、味がわかりにくくなることがあります。</p></article>
</div>
<p>そのため、亜鉛が足りない人の味覚障害には、亜鉛をおぎなう治療が行われます<sup>[1]</sup>。</p>
{voice('放射線治療でも亜鉛が使われてへるのか、気になって調べました。')}

<h2>がん治療の味覚障害に、亜鉛サプリは効きますか？</h2>
<p>研究の結果は、<b>分かれています</b>。</p>
<table class="info"><colgroup><col style="width:30%"><col style="width:70%"></colgroup>
<thead><tr><th>研究</th><th>結果</th></tr></thead><tbody>
<tr><th scope="row">効いた</th><td>頭や首の放射線治療で、亜鉛を飲んだ人は味が早く戻った<sup>[2]</sup></td></tr>
<tr><th scope="row">差がなかった</th><td>より大きな研究では、亜鉛で味覚障害は防げなかった<sup>[3]</sup></td></tr>
<tr><th scope="row">粘膜を守る</th><td>亜鉛を含む薬のうがいで、口内炎が軽くなった報告もある<sup>[4]</sup></td></tr>
</tbody></table>
<p>表のとおり、「亜鉛を飲めば必ず味が戻る」とは言えません。ただ、食事がとれず<b>亜鉛が足りていない人</b>には、意味がある可能性があります。</p>
{f('fig1','明るいキッチンで、男性が小さな皿の料理を口に運び、味を確かめている横顔の写真','味の戻り方は、人によってちがいます。')}

<h2>どれくらい飲めばいいですか？</h2>
<p>日本人の食事摂取基準では、亜鉛の1日の推奨量は<b>成人男性で11mg、女性で8mg</b>です<sup>[5]</sup>。</p>
{voice('亜鉛と、カルノシンという成分が結びついたサプリを持っていました。どれくらい飲めばいいのか、迷いました。')}
<div class="cards">
<article class="card"><h3>とりすぎに注意</h3><p>上限は成人男性で1日40〜45mg、女性で35mgです<sup>[5]</sup>。長くとりすぎると、銅が足りなくなることがあります。</p></article>
<article class="card"><h3>主治医に相談</h3><p>治療中は、薬との飲み合わせや、血液検査の結果も見て判断します。</p></article>
</div>
<p>市販のサプリなら、{plink('ネイチャーメイド 亜鉛','https://item.rakuten.co.jp/rakuten24/c022279458077/')}のように、1粒の量がわかりやすいものを選びましょう。亜鉛とカルノシンが結びついた{plink('ペプジンGI','https://item.rakuten.co.jp/iherb-official/2467/')}は、胃の薬「ポラプレジンク」と同じ成分です。</p>
{tip('亜鉛サプリは、空腹時に飲むと気持ち悪くなることがあります。食後に飲むと楽なことが多いです。','食後に飲む')}

<h2>味はどんな順番で戻りましたか？</h2>
<p>味の戻り方は、人によってちがいます。私の場合は、<b>塩味</b>から少しずつ感じるようになりました。</p>
{voice('塩水でうがいをしたとき、のどの奥で少しだけ塩味を感じた気がしました。')}
{f('fig2','窓辺のテーブルに、塩の入った小皿と水のコップが置かれた静かな写真','少しずつ、味がわかるようになっていきます。')}
<p>味覚がいつ戻るかは、<a href="/taste-recovery/">放射線・抗がん剤で味がしない。味覚はいつ戻る？</a>で紹介しています。</p>

<h2>この記事で紹介した商品</h2>
{shop([('ネイチャーメイド 亜鉛','1粒の量がわかりやすい、亜鉛のサプリメント。','https://item.rakuten.co.jp/rakuten24/c022279458077/'),('ドクターズベスト ペプジンGI','亜鉛とカルノシンが結びついたサプリメント。','https://item.rakuten.co.jp/iherb-official/2467/')])}

{today(['味がわからない日を、メモに残す','亜鉛サプリを考えているなら、主治医に相談する','食べられるときは、肉・魚・卵・豆など亜鉛の多い食品をとる'])}
{consult('味がわからない状態が何か月も続く、食事がとれず体重がへっている。こんなときは、主治医に相談してください。血液検査で亜鉛を調べることもできます。')}

{refs(['Heckmann SM, Hujoel P, Habiger S, et al. Zinc gluconate in the treatment of dysgeusia—a randomized clinical trial. J Dent Res. 2005;84(1):35-38.','Ripamonti C, Zecca E, Brunelli C, et al. A randomized, controlled clinical trial to evaluate the effects of zinc sulfate on cancer patients with taste alterations caused by head and neck irradiation. Cancer. 1998;82(10):1938-1945.','Halyard MY, Jatoi A, Sloan JA, et al. Does zinc sulfate prevent therapy-induced taste alterations in head and neck cancer patients? Results of phase III double-blind, placebo-controlled trial from the North Central Cancer Treatment Group (N01C4). Int J Radiat Oncol Biol Phys. 2007;67(5):1318-1322.','Watanabe T, Ishihara M, Matsuura K, et al. Polaprezinc prevents oral mucositis associated with radiochemotherapy in patients with head and neck cancer. Int J Cancer. 2010;127(8):1984-1990.','厚生労働省. 日本人の食事摂取基準（2020年版）.'])}
'''
