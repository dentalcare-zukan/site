# 記事46：乳酸菌サプリは歯周病に効く？
from parts import *
SLUG = '/probiotics-periodontitis/'
PFX = 'probio'
CAT = '歯みがき粉・洗口液'
TITLE = '乳酸菌サプリ（ロイテリ菌など）は歯周病に効く？｜最新の研究と歯周病専門医の考え'
DESC = 'ロイテリ菌などの口の乳酸菌サプリは、歯周病の治療の補助として一定の効果が報告されています。ただし基本は歯みがきです。歯周病専門医が、最新の研究と使い方を紹介します。'
DATE = '2026年12月15日'
ISO = '2026-12-15'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','朝のキッチンカウンターに、白いサプリメントのボトルと小皿の白いタブレット、水のグラスが置かれた写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['口の乳酸菌サプリは、歯周病の治療の<b>補助として一定の効果</b>が報告されています','研究では、<b>ロイテリ菌</b>の結果がいちばんよいとされています','ただし基本は<b>歯みがき</b>。サプリだけで歯周病は治りません'])}

<p>「歯周病に乳酸菌がいい」と聞いたことはありませんか。ドラッグストアやネットでも、口の乳酸菌サプリが増えています。</p>
<p>この記事では、最新の研究と、歯周病専門医の考えを紹介します。</p>

<h2>乳酸菌サプリは、歯周病に効きますか？</h2>
<p>歯周病専門医は、<b>一定の効果はある</b>と考えています。</p>
{voice('基本はブラッシングです。ただ、アメリカにいたとき、口の乳酸菌について研究している人を見ていたので、一定の効果はあると思っています。')}
<p>口の乳酸菌サプリは、よい菌をふやして、歯周病菌がふえにくい環境をつくる考え方です。「プロバイオティクス」と呼ばれます。</p>

<h2>最新の研究では、どこまでわかっていますか？</h2>
<p>2024年に、33の研究（1,290人）をまとめた分析が報告されました<sup>[1]</sup>。歯周病の治療（歯石とり）に、乳酸菌を足した効果を調べています。</p>
<div class="cards">
<article class="card"><h3>いちばん効果が高い菌</h3><p>比べた菌の中で、<b>ロイテリ菌</b>がもっとも効果が高いとされました<sup>[1]</sup>。</p></article>
<article class="card"><h3>歯周ポケット</h3><p>ロイテリ菌を足すと、3か月以降も、ポケットが平均<b>約0.8mm</b>多く浅くなりました<sup>[1]</sup>。</p></article>
<article class="card"><h3>歯ぐきの出血</h3><p>短い期間では、出血する部位が<b>約13〜33%</b>多く減りました<sup>[1]</sup>。</p></article>
<article class="card"><h3>確かさ</h3><p>研究の質は「低い〜とても低い」とされ、今後の研究で結果が変わる可能性があります<sup>[1]</sup>。</p></article>
</div>
<p>ヨーロッパ歯周病学会のガイドライン（2020年）は、根拠が足りないとして、治療の補助に使うことをすすめていません<sup>[2]</sup>。</p>
<p>研究では効果の報告がふえていますが、ガイドラインは慎重です。歯周病専門医は、これをふまえて「基本は歯みがき、乳酸菌は補助」と考えています。</p>
{f('fig1','木のテーブルに、白い器のヨーグルトと木のスプーン、ブルーベリーが置かれた写真','食べ物の乳酸菌と、口のための乳酸菌は、種類が違います。')}

<h2>どんな商品がありますか？</h2>
<p>口のためのものは、<b>なめて溶かすタブレット</b>が多いです。</p>
<table class="info"><colgroup><col style="width:34%"><col style="width:66%"></colgroup>
<thead><tr><th>選ぶポイント</th><th>くわしく</th></tr></thead><tbody>
<tr><th scope="row">菌の種類</th><td>研究の多い「ロイテリ菌（L. reuteri）」を含むものを選びます</td></tr>
<tr><th scope="row">形</th><td>口の中でゆっくり溶かすタブレット。かまずになめます</td></tr>
<tr><th scope="row">タイミング</th><td>歯みがきのあと、寝る前などに。毎日続けることが大切です</td></tr>
</tbody></table>
<p>ロイテリ菌のタブレットでは、{plink('プロデンティス','https://item.rakuten.co.jp/biogaiajapan/pd30tabx1/')}が、歯周病の研究でよく使われています。</p>
{f('fig2','夜のベッドサイドに、白いピルケースと水のグラスが置かれた写真','寝る前の歯みがきのあとに、なめて溶かします。')}

<h2>この記事で紹介した商品</h2>
{shop([('プロデンティス（ロイテリ菌）', 'ロイテリ菌のタブレットです。歯周病の研究で多く使われています。1日1粒をなめて溶かします。', 'https://item.rakuten.co.jp/biogaiajapan/pd30tabx1/')])}

{today(['乳酸菌より先に、歯みがきと歯と歯のあいだのケアを見直す','使うなら、ロイテリ菌を含むタブレットを選ぶ','歯ぐきから血が出るなら、歯科医院で検査を受ける'])}
{consult('歯ぐきから血が出る、腫れている、歯がぐらぐらする。こんなときは、サプリで様子を見ずに、歯科医院で歯周病の検査を受けてください。')}

{refs(['Duarte de Mendonça C, da Mata ADSP, Azevedo LFR, Marques JF, Silveira JML, Marques DNDS. Probiotics in the non-surgical treatment of periodontitis: a systematic review and network meta-analysis. BMC Oral Health. 2024;24:1224.','Sanz M, Herrera D, Kebschull M, et al. Treatment of stage I-III periodontitis—The EFP S3 level clinical practice guideline. J Clin Periodontol. 2020;47 Suppl 22:4-60.'])}
'''
