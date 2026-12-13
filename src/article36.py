# 記事36：インプラントは何年もつ？
from parts import *
SLUG = '/implant-longevity/'
PFX = 'implife'
CAT = '歯間ブラシ・フロス'
TITLE = 'インプラントは何年もつ？｜長持ちする人と、早くだめになる人の違い'
DESC = 'インプラントは、10年後も9割以上が残ると報告されています。ただし、メインテナンスに通わない人、糖尿病や喫煙がある人は、早くだめになりやすいです。歯周病専門医が、長持ちさせるコツを紹介します。'
DATE = '2026年12月13日'
ISO = '2026-12-13'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','朝の光が入る食卓に、木の皿にのった焼きたてのパンと赤いりんご、白いマグカップが置かれた写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['インプラントは、<b>10年後も9割以上</b>が残ると報告されています','トラブルには、すぐ直せる<b>小さい問題</b>と、だめになる<b>大きい問題</b>があります','長持ちしない人は、<b>メインテナンスに通わない人</b>。糖尿病や喫煙も影響します'])}

<p>「インプラントは、何年もつのですか？」。診療室でよく聞かれる質問です。</p>
<p>この記事では、インプラントの寿命と、長持ちさせるために大切なことを紹介します。</p>

<h2>インプラントは、何年もちますか？</h2>
<p>研究では、<b>10年後も9割以上が残っている</b>と報告されています<sup>[1]</sup>。</p>
<div class="cards">
<article class="card"><h3>10年後に残っている割合</h3><p>多くの研究をまとめると、約<b>96%</b>のインプラントが10年後も残っていました<sup>[1]</sup>。</p></article>
<article class="card"><h3>インプラント周囲炎</h3><p>インプラントを入れた人の約<b>5人に1人</b>に、インプラント周囲炎が見られました<sup>[3]</sup>。</p></article>
</div>
<p>多くの人で長く使えます。ただし、だれでも同じようにもつわけではありません。</p>

<h2>どんなトラブルが起こりますか？</h2>
<p>歯周病専門医は、トラブルを<b>「小さい問題」と「大きい問題」</b>に分けて考えています。</p>
{voice('インプラントには、私が「大きい問題」と「小さい問題」と呼んでいる、2種類の問題があります。小さい問題は、上の歯をとめるネジがゆるんだり、上の歯が欠けたりする問題です。')}
<table class="info"><colgroup><col style="width:26%"><col style="width:37%"><col style="width:37%"></colgroup>
<thead><tr><th></th><th>小さい問題</th><th>大きい問題</th></tr></thead><tbody>
<tr><th scope="row">例</th><td>ネジのゆるみ、上の歯の欠け</td><td>インプラントが抜ける、インプラント周囲炎</td></tr>
<tr><th scope="row">直しやすさ</th><td>かんたんに直せます</td><td>インプラント治療そのものがだめになることがあります</td></tr>
<tr><th scope="row">起こる時期</th><td>使いはじめて1年以上たってから多い</td><td>手術のあと早い時期や、何年もたってから</td></tr>
</tbody></table>
<p>ネジのゆるみや欠けは、研究でもよく見られるトラブルです<sup>[2]</sup>。</p>
{voice('小さい問題は、多くの場合、患者さんが何かをしたわけではありません。技工上の問題だったり、製品の問題だったりすると考えています。一方で、インプラントが抜けてしまうような大きい問題は、術者側の問題であることが多いです。')}
{f('fig1','洗面台の縁のガラスのコップに、ワンタフトブラシと歯間ブラシが立てられた写真','インプラントのまわりは、細いブラシで毎日きれいにします。')}

<h2>長持ちしない人には、どんな特徴がありますか？</h2>
<p>いちばん大きいのは、<b>メインテナンスに通わない</b>ことです。</p>
{voice('インプラント周囲炎も、大きい問題に入ります。これは、歯みがきや定期的なメインテナンスにきちんと来ないことが要因です。だから、長持ちしない人は「メンテに通わない人」とも言えます。また、糖尿病や喫煙も、インプラントを早くだめにしてしまいます。')}
<div class="cards">
<article class="card"><h3>メインテナンスに通う人</h3><p>5年間で、インプラント周囲炎になったのは<b>約18%</b>でした<sup>[4]</sup>。</p></article>
<article class="card"><h3>通わなかった人</h3><p>同じ5年間で、<b>約44%</b>がインプラント周囲炎になりました<sup>[4]</sup>。</p></article>
</div>
<p>糖尿病や喫煙は、インプラント周囲炎のリスクを高めると考えられています<sup>[5]</sup>。くわしくは<a href="/diabetes-periodontitis/">糖尿病と歯周病</a>、<a href="/smoking-periodontitis/">たばこと歯周病</a>で紹介しています。</p>

<h2>長持ちさせるために、何をすればいいですか？</h2>
<p><b>毎日のお手入れ</b>と、<b>定期的なメインテナンス</b>の2つです。</p>
<table class="info"><colgroup><col style="width:34%"><col style="width:66%"></colgroup>
<thead><tr><th>やること</th><th>くわしく</th></tr></thead><tbody>
<tr><th scope="row">毎日のお手入れ</th><td>歯ブラシに加えて、ワンタフトブラシやフロスでインプラントのまわりをみがきます</td></tr>
<tr><th scope="row">メインテナンス</th><td>歯科医院で、検査とクリーニングを定期的に受けます</td></tr>
<tr><th scope="row">全身の管理</th><td>糖尿病がある人は血糖値を整え、たばこを吸う人は禁煙を考えます</td></tr>
</tbody></table>
<p>道具の選び方は、<a href="/implant-care/">インプラントのお手入れ道具</a>で紹介しています。</p>
{f('fig2','玄関の木の棚に、小さな卓上カレンダーと鍵、青い花を生けた一輪挿しが置かれた写真','メインテナンスの予定は、目につく場所に書いておきましょう。')}

<h2>この記事で紹介した商品</h2>
{shop([('プラウト ワンタフトブラシ', '先が山型のワンタフトブラシです。インプラントのまわりに届きます。', 'https://item.rakuten.co.jp/iiha/20000030/'), ('オーラルケア フロアフロス', '歯科医院専売のフロスです。細い繊維が汚れをからめ取ります。', 'https://item.rakuten.co.jp/d-fit/pppp25/'), ('オーラルB スーパーフロス', 'スポンジ部分で、インプラントやブリッジの下を掃除できます。', 'https://item.rakuten.co.jp/kkpli/oralb-superfloss1/')])}

{today(['インプラントのまわりから血が出ないか、歯みがきのときに確かめる','ワンタフトブラシかフロスで、インプラントのまわりをみがく','次のメインテナンスの予約日を確かめる'])}
{consult('インプラントのまわりから血や膿が出る、歯ぐきが腫れる、上の歯がぐらぐらする。こんなときは、早めに歯科医院に相談してください。ネジのゆるみも、早めに見てもらえば、かんたんに直せることが多いです。')}

{refs(['Howe MS, Keys W, Richards D. Long-term (10-year) dental implant survival: a systematic review and sensitivity meta-analysis. J Dent. 2019;84:9-21.','Pjetursson BE, Thoma D, Jung R, Zwahlen M, Zembic A. A systematic review of the survival and complication rates of implant-supported fixed dental prostheses (FDPs) after a mean observation period of at least 5 years. Clin Oral Implants Res. 2012;23 Suppl 6:22-38.','Derks J, Tomasi C. Peri-implant health and disease. A systematic review of current epidemiology. J Clin Periodontol. 2015;42 Suppl 16:S158-S171.','Costa FO, Takenaka-Martinez S, Cota LO, et al. Peri-implant disease in subjects with and without preventive maintenance: a 5-year follow-up. J Clin Periodontol. 2012;39(2):173-181.','Schwarz F, Derks J, Monje A, Wang HL. Peri-implantitis. J Clin Periodontol. 2018;45 Suppl 20:S246-S266.'])}
'''
