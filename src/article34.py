# 記事34：日中の食いしばり
from parts import *
SLUG = '/daytime-clenching/'
PFX = 'clench'
CAT = '舌・入れ歯・マウスピース'
TITLE = '日中の食いしばり｜集中すると、かみしめている。口を動かして時間を減らす'
DESC = '仕事や家事に集中すると、知らないうちに歯を食いしばっていることがあります。歯周病専門医が、日中の食いしばりを減らす工夫を紹介します。'
DATE = '2026年12月12日'
ISO = '2026-12-12'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','木のデスクにノートパソコンと、小さなミントグリーンの丸いシールが置かれた写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['上下の歯は、ふだんは<b>離れているのが自然</b>です','集中すると、<b>知らないうちに食いしばり</b>やすくなります','<b>小さく口ずさむ</b>、<b>ガムをかむ</b>など、口を動かして時間を減らしましょう'])}

<p>夕方になると、あごがだるい。気づくと、奥歯をぐっとかみしめている。</p>
<p>この記事では、日中の食いしばりを減らす工夫を紹介します。</p>

<h2>食いしばりは、よくあることですか？</h2>
<p>はい。<b>起きているあいだの食いしばり</b>は、大人の2〜3割にあると報告されています<sup>[1]</sup>。</p>
<div class="cards">
<article class="card"><h3>起きている間の食いしばり</h3><p>大人の<b>約22〜31%</b>にあると報告されています<sup>[1]</sup>。</p></article>
<article class="card"><h3>歯がふれている時間</h3><p>食事や会話をふくめても、1日<b>約17.5分</b>ほどとされています<sup>[2]</sup>。</p></article>
</div>
<p>本来、上下の歯は、食べるときと飲みこむとき以外は離れています。長い時間かみしめると、歯やあごに負担がかかります<sup>[3]</sup>。</p>
<table class="info"><colgroup><col style="width:34%"><col style="width:66%"></colgroup>
<thead><tr><th>負担がかかる場所</th><th>起こりやすいこと</th></tr></thead><tbody>
<tr><th scope="row">歯</th><td>すり減る、欠ける、しみる</td></tr>
<tr><th scope="row">あご</th><td>だるい、痛い、口を開けにくい</td></tr>
<tr><th scope="row">歯ぐき</th><td>歯周病がある歯に強い力がかかると、ゆれが大きくなることがあります</td></tr>
</tbody></table>

<h2>どうして、食いしばってしまうのですか？</h2>
<p>いちばん多いのは、<b>集中しているとき</b>です。</p>
<p>パソコン作業、運転、スマホ、家事。何かに集中すると、口を閉じて歯をかみしめやすくなります。</p>
{voice('集中すると、どうしても食いしばったりしてしまうものです。だからこそ、食いしばる時間を減らす工夫が大切です。')}
{f('fig1','白いタオルから湯気が立ちのぼる、あたたかい雰囲気の写真','あごがこわばったら、蒸しタオルで温めるのもひとつの方法です。')}

<h2>どうすれば、食いしばりを減らせますか？</h2>
<p>歯周病専門医は、<b>口を動かす時間を増やす</b>ことをすすめています。</p>
{voice('事務の仕事で数字を打ちこむような作業なら、それを人に聞こえないくらいの声で口ずさむと、食いしばる時間を減らせます。職場的に問題がなければ、ガムをかむのもいいです。食事の準備をしながら歌うのもいいかもしれませんね。日中は、話したり、ガムをかんだりすることで、食いしばりを防ぐことができますよ。')}
<table class="info"><colgroup><col style="width:34%"><col style="width:66%"></colgroup>
<thead><tr><th>場面</th><th>工夫</th></tr></thead><tbody>
<tr><th scope="row">事務作業</th><td>打ちこむ数字や文字を、小さな声で口ずさみます</td></tr>
<tr><th scope="row">職場でOKなら</th><td>{plink('キシリトールガム','https://item.rakuten.co.jp/d-fit/hhhh57/')}などのガムをかんで、ずっとかみしめる時間を減らします</td></tr>
<tr><th scope="row">家事のとき</th><td>料理や片づけをしながら、歌ったり話したりします</td></tr>
<tr><th scope="row">気づいたとき</th><td>唇は閉じたまま、上下の歯を離して力をぬきます</td></tr>
</tbody></table>
<p>口ずさんだり、話したりしているあいだは、歯をかみしめ続けることができません。それが、食いしばりを減らすしくみです。</p>
<p>パソコンや机に小さなシールを貼り、目に入ったら歯を離す合図にするのも方法です。</p>
{f('fig2','窓辺で両腕を上にのばしてストレッチをする人の後ろ姿の写真','ときどき体をのばして、力をぬく時間をつくりましょう。')}
<p>寝ているあいだの歯ぎしりには、マウスピースが使われます。くわしくは<a href="/night-guard/">歯ぎしり用マウスピースは市販でいい？</a>で紹介しています。</p>

<h2>この記事で紹介した商品</h2>
{shop([('キシリトールガム 歯科専用 ボトル', '歯科専用のキシリトール100%ガムです。日中、口を動かすきっかけになります。', 'https://item.rakuten.co.jp/d-fit/hhhh57/')])}

{today(['今、上下の歯がふれていないか確かめる','集中する作業のとき、小さく口ずさんでみる','パソコンに小さなシールを貼り、見たら歯を離す'])}
{consult('あごが痛い、口が開けにくい、歯がしみる、つめ物がよくとれる。こんなときは、歯科医院に相談してください。歯がすり減っていないかも見てもらえます。')}

{refs(['Manfredini D, Winocur E, Guarda-Nardini L, Paesani D, Lobbezoo F. Epidemiology of bruxism in adults: a systematic review of the literature. J Orofac Pain. 2013;27(2):99-110.','Graf H. Bruxism. Dent Clin North Am. 1969;13(3):659-665.','Lobbezoo F, Ahlberg J, Raphael KG, et al. International consensus on the assessment of bruxism: report of a work in progress. J Oral Rehabil. 2018;45(11):837-844.'])}
'''
