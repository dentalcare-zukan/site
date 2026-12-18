# 記事87：リブレ2で食後血糖値を測ってみた
from parts import *
SLUG = '/post-meal-blood-sugar-libre/'
PFX = 'libre'
CAT = 'がん治療と口のケア'
TITLE = '食後の血糖値、自分で測ったら242まで上がった｜リブレ2で分かったことを歯周病専門医がまとめました'
DESC = '腕に貼るセンサー「フリースタイルリブレ2」で、食後の血糖値を測ってみました。幕の内弁当で242、焼きそばで174。食後のスクワットやウォーキングで下がることも分かりました。血糖値と歯周病の関係とあわせて、歯周病専門医がまとめます。'
DATE = '2026年12月18日'
ISO = '2026-12-18'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','木のテーブルの上に置かれた、ごはんとおかずが詰まった和風の幕の内弁当の写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['腕に貼るセンサーで測ると、<b>ふつうの食事でも血糖値は大きく上がる</b>ことがありました','<b>食後すぐに体を動かす</b>と、血糖値は早く下がりました','血糖値が高い状態が続くと、<b>歯周病も悪くなりやすく</b>なります'])}

<p>健康診断の血糖値は、朝ごはんを食べる前の数字です。<b>食後にどこまで上がるか</b>は分かりません。</p>
<p>そこで、腕に貼るセンサー「リブレ2」で、自分の食後の血糖値を測ってみました。</p>
<p>この記事では、測って分かったことを、歯周病専門医の目で整理します。</p>

<h2>リブレ2とは、どんなものですか？</h2>
<p>{plink('フリースタイルリブレ2','https://item.rakuten.co.jp/thephage/phage_freestylelibre/')}は、二の腕に貼る小さなセンサーです。皮ふの下の水分から、血糖値を<b>24時間ずっと</b>測ります。</p>
<p>貼るときに細い針が皮ふに入りますが、そのあとは指に針を刺す必要はありません。スマホで数字を見られます。</p>
{tip('リブレ2は医療機器です。糖尿病の治療中の人や、薬を飲んでいる人は、使う前に主治医に相談してください。','医療機器です')}
{f('fig1','明るい洗面所で、男性の二の腕の裏側に、小さな丸い白いセンサーが貼られている様子のアップの写真','二の腕に貼る、500円玉ほどの大きさのセンサーです。')}

<h2>食後の血糖値は、どこまで上がりましたか？</h2>
{voice('焼きそばと麻婆豆腐では、174まで上がりました。幕の内弁当では、食後30分ほどで242まで上がっていました。')}
<table class="info"><colgroup><col style="width:58%"><col style="width:42%"></colgroup>
<thead><tr><th>食事</th><th>最高値<br />（mg/dL）</th></tr></thead><tbody>
<tr><th scope="row">幕の内弁当</th><td>242</td></tr>
<tr><th scope="row">焼きそば・麻婆豆腐</th><td>174</td></tr>
<tr><th scope="row">玄米・もち麦ごはん、納豆、生卵、味噌汁</th><td>131</td></tr>
</tbody></table>
<p>糖尿病でない人の食後の血糖値は、多くが140 mg/dL未満におさまるとされています。</p>
<p>日本のふつうのお弁当でも、ここまで上がることに驚きました。ごはんの量が多いと、それだけ上がります。</p>
<p>玄米ともち麦に変えると、上がり方はゆるやかになりました。それでも、ゼロにはなりません。</p>

<h2>どうすれば、血糖値は下がりましたか？</h2>
{voice('19時12分に食べはじめ、19時25分に172、19時40分に136。そのあとスクワットをして、20時44分には123まで下がりました。ウォーキングをしないと、なかなか100以下にはなりませんでした。')}
<div class="cards">
<article class="card"><h3>食後に動く</h3><p>食後すぐのスクワットや短い散歩は、血糖値の上がりをおさえます<sup>[1]</sup>。</p></article>
<article class="card"><h3>主食を選ぶ</h3><p>白いごはんを、{plink('もち麦','https://item.rakuten.co.jp/rakuten24/75291/')}や玄米に変えると、上がり方がゆるやかになります。</p></article>
<article class="card"><h3>お酢をとる</h3><p>食事と一緒にお酢をとると、食後の血糖値の上がりがおさえられたという報告があります<sup>[2]</sup>。</p></article>
</div>
<p>私も朝、りんご酢を飲んでみました。116だった血糖値は112で、飲んですぐ大きく下がるものではありませんでした。お酢は、<b>食事と一緒に</b>とるのがポイントです。{plink('ミツカン りんご黒酢','https://item.rakuten.co.jp/rakuten24/73657/')}のような飲むお酢なら続けやすいです。</p>
{f('fig2','明るい食卓に、もち麦ごはん、納豆、味噌汁、生卵が並んだ和朝食の写真','主食をもち麦や玄米に変えるだけでも、上がり方が変わります。')}

<h2>血糖値と歯周病は、関係ありますか？</h2>
<p>あります。血糖値が高い状態が続くと、体の炎症が強くなり、<b>歯周病が悪化しやすく</b>なります<sup>[3]</sup>。</p>
<p>逆に、歯周病を治療すると、血糖のコントロール（HbA1c）が少しよくなることも分かっています<sup>[3]</sup>。</p>
<p>血糖値と歯ぐきは、おたがいに影響しあっています。くわしくは<a href="/diabetes-periodontitis/">糖尿病と歯周病の関係</a>で紹介しています。</p>

<h2>この記事で紹介した商品</h2>
{shop([('フリースタイルリブレ2 センサー','二の腕に貼って、血糖値を24時間測るセンサー。医療機器です。','https://item.rakuten.co.jp/thephage/phage_freestylelibre/'),('はくばく もち麦ごはん','白いごはんに混ぜて炊くだけ。食物繊維がとれます。','https://item.rakuten.co.jp/rakuten24/75291/'),('ミツカン りんご黒酢','水や炭酸で割って飲めるお酢です。','https://item.rakuten.co.jp/rakuten24/73657/')])}

{today(['食後すぐに、10分だけ歩くかスクワットをする','白いごはんに、もち麦を混ぜて炊いてみる','健康診断の血糖値とHbA1cを見直す'])}
{consult('のどが渇く、尿の回数が多い、体重が急に減った、健康診断で血糖値を指摘された。こんなときは内科に相談してください。歯ぐきの出血や腫れがあれば、歯科医院にも相談しましょう。')}

{refs(['Buffey AJ, Herring MP, Langley CK, Donnelly AE, Carson BP. The Acute Effects of Interrupting Prolonged Sitting Time in Adults with Standing and Light-Intensity Walking on Biomarkers of Cardiometabolic Health in Adults: A Systematic Review and Meta-analysis. Sports Med. 2022;52(8):1765-1787.','Johnston CS, Kim CM, Buller AJ. Vinegar improves insulin sensitivity to a high-carbohydrate meal in subjects with insulin resistance or type 2 diabetes. Diabetes Care. 2004;27(1):281-282.','Preshaw PM, Alba AL, Herrera D, et al. Periodontitis and diabetes: a two-way relationship. Diabetologia. 2012;55(1):21-31.'])}
'''
