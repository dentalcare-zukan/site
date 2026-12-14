# 記事33：子どものフッ素
from parts import *
SLUG = '/kids-fluoride/'
PFX = 'kidsfl'
CAT = '歯みがき粉・洗口液'
TITLE = '子どものフッ素｜歯科医院の塗布は補助。主役は毎日の歯みがき'
DESC = '子どものむし歯予防で、歯科医院のフッ素塗布は補助です。主役は、毎日のフッ素入り歯みがき剤。歯周病専門医が、年齢ごとの量と、親ができることを紹介します。'
DATE = '2026年12月12日'
ISO = '2026-12-12'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','明るい洗面所に、子ども用の小さな踏み台と、カラフルな歯ブラシが置かれた写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['歯科医院のフッ素塗布は<b>補助</b>です。主役は<b>毎日のホームケア</b>です','年齢に合った量の<b>フッ素入り歯みがき剤</b>を、毎日使いましょう','<b>親の口をきれいに保つ</b>ことも、子どものむし歯予防になります'])}

<p>3か月ごとに、子どもを歯科医院のフッ素塗布に連れていく。それだけで大丈夫でしょうか。</p>
<p>この記事では、子どものフッ素の使い方と、親ができることを紹介します。</p>

<h2>歯科医院のフッ素塗布だけで、むし歯は防げますか？</h2>
<p>歯周病専門医は、<b>フッ素塗布はあくまで補助</b>だと考えています。</p>
{voice('3か月に1回などの、歯科医院で行うフッ素塗布は、あくまで補助的なものです。本当のむし歯予防は、毎日のホームケアだと、あらためて知っていただきたいです。')}
<div class="cards">
<article class="card"><h3>歯科医院のフッ素塗布</h3><p>濃いフッ素を、数か月に1回ぬります。毎日のケアを助ける役目です。</p></article>
<article class="card"><h3>毎日の歯みがき剤</h3><p>うすいフッ素を、毎日くり返し届けます。むし歯予防の土台です。</p></article>
</div>
<p>研究では、どちらにもむし歯を減らす効果が認められています<sup>[2][3]</sup>。</p>
<div class="cards">
<article class="card"><h3>フッ素入り歯みがき剤</h3><p>フッ素なしとくらべて、むし歯が<b>約24%</b>少なくなりました<sup>[2]</sup>。</p></article>
<article class="card"><h3>歯科医院のフッ素塗布</h3><p>乳歯で、むし歯が<b>約37%</b>少なくなりました<sup>[3]</sup>。</p></article>
</div>
<p>数字だけ見ると、塗布の効果が大きく見えます。ただ、塗布は数か月に1回です。歯周病専門医は、毎日続くホームケアを土台と考えています。</p>

<h2>歯みがき剤は、どのくらいの量を使えばいいですか？</h2>
<p><b>年齢によって、量とフッ素の濃さ</b>が決まっています<sup>[1]</sup>。</p>
<table class="info"><colgroup><col style="width:26%"><col style="width:40%"><col style="width:34%"></colgroup>
<thead><tr><th>年齢</th><th>量<br>（目安）</th><th>フッ素の濃さ</th></tr></thead><tbody>
<tr><th scope="row">0〜2歳</th><td>米つぶくらい<br>（1〜2mm）</td><td>1000ppm</td></tr>
<tr><th scope="row">3〜5歳</th><td>グリーンピースくらい<br>（5mm）</td><td>1000ppm</td></tr>
<tr><th scope="row">6歳〜大人</th><td>歯ブラシ全体<br>（1.5〜2cm）</td><td>1400〜1500ppm</td></tr>
</tbody></table>
<p>0〜2歳は、歯が生えはじめたら使います。みがいたあとは、歯みがき剤をはき出します。うがいは、少しの水で1回だけにしましょう。フッ素が口に残りやすくなります<sup>[1]</sup>。</p>
{f('fig1','小さな歯ブラシの先に、少しだけ歯みがきジェルをのせた写真','小さい子は、米つぶくらいの量で十分です。')}
{voice('子どもをフッ素塗布のために歯科医院に連れていく時点で、子どものためを思う、素晴らしい親御さんです。そこにプラスして、子ども用のフッ素入り歯みがきジェルを毎日使っていくことで、予防ができます。')}
<p>子ども用には、{plink('チェックアップ kodomo','https://item.rakuten.co.jp/officekanna/kodomo3set-eraberu/')}のように、味を選べるものが続けやすいです。</p>

<h2>親にできることは、ほかにありますか？</h2>
<p><b>親自身の口をきれいに保つ</b>ことです。</p>
<p>むし歯の原因菌は、身近な大人から子どもにうつることが多いと考えられています<sup>[4]</sup>。</p>
<div class="cards">
<article class="card"><h3>うつりやすい時期</h3><p>ある研究では、むし歯菌がうつりやすいのは<b>1歳7か月〜2歳7か月</b>ごろでした<sup>[4]</sup>。</p></article>
<article class="card"><h3>親の歯みがきを見せる</h3><p>親が歯みがきする姿は、子どもにとって毎日のお手本になります。</p></article>
</div>
{voice('親御さんご自身の口の中をきれいに保つことも、子どものむし歯予防に効果的です。生物学的な遺伝子（GENE）のほかに、ミーム（MEME）という文化的な遺伝があります。これは、親が子どもに伝えていくことが欠かせません。親が口の中をきれいにしている姿は、子どもにとって大事です。')}
<p>「ミーム」は、まねによって人から人へ伝わる文化や習慣のことです<sup>[5]</sup>。歯みがきの習慣も、そのひとつです。</p>
{f('fig2','子どもの小さな手と大人の手が、洗面所でコップを一緒に持っている写真','歯みがきの習慣は、親から子へ伝わります。')}
<p>仕上げみがきのコツは<a href="/kids-finishing-brushing/">子どもの仕上げみがきは何歳まで？</a>で紹介しています。</p>

<h2>この記事で紹介した商品</h2>
{shop([('チェックアップ kodomo', '歯科医院向けの、子ども用フッ素入り歯みがき剤です。味が選べます。', 'https://item.rakuten.co.jp/officekanna/kodomo3set-eraberu/')])}

{today(['使っている歯みがき剤のフッ素の濃さを、箱で確かめる','年齢に合った量を、歯ブラシにのせてみる','親も、歯科医院で検診を受ける'])}
{consult('歯に白くにごった部分や、茶色い部分がある。冷たいものや甘いものをしみると言う。こんなときは、早めに歯科医院に相談してください。')}

{refs(['日本口腔衛生学会・日本小児歯科学会・日本歯科保存学会・日本老年歯科医学会. 4学会合同のフッ化物配合歯磨剤の推奨される利用方法. 2023.','Marinho VC, Higgins JP, Logan S, Sheiham A. Fluoride toothpastes for preventing dental caries in children and adolescents. Cochrane Database Syst Rev. 2003;(1):CD002278.','Marinho VC, Worthington HV, Walsh T, Clarkson JE. Fluoride varnishes for preventing dental caries in children and adolescents. Cochrane Database Syst Rev. 2013;(7):CD002279.','Caufield PW, Cutter GR, Dasanayake AP. Initial acquisition of mutans streptococci by infants: evidence for a discrete window of infectivity. J Dent Res. 1993;72(1):37-45.','Dawkins R. The Selfish Gene. Oxford University Press; 1976.'])}
'''
