# 記事21：糖尿病と歯周病
from parts import *
SLUG = '/diabetes-periodontitis/'
PFX = 'diab'
CAT = '歯間ブラシ・フロス'
TITLE = '糖尿病と歯周病の関係｜どちらも「生活習慣」から見直す'
DESC = '糖尿病と歯周病の関係を歯周病専門医が解説。歯周病の治療で血糖値の目安（HbA1c）が下がったという研究もあります。どちらかの病気があれば、もう片方にも気をつけて生活習慣を見直しましょう。'
DATE = '2026年12月9日'
ISO = '2026-12-09'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','朝の食卓に、焼き魚とサラダの和定食、歯ブラシ、水のグラスが並んだ写真',hero=True)}
{meta(DATE)}
{concl(['糖尿病と歯周病は、<b>おたがいに悪くし合う</b>関係です','歯周病を治すと、<b>血糖値の目安が下がった</b>という研究があります','どちらかがあれば、<b>生活習慣ごと</b>見直すのが近道です'])}

<p>「糖尿病の人は歯周病に気をつけて」と聞いたことはありませんか？</p>
<p>この記事では、2つの病気の関係と、今日からできることを紹介します。</p>

<h2>糖尿病と歯周病は、なぜ関係があるのですか？</h2>
<p>2つの病気は、<b>おたがいに悪くし合う</b>ことがわかっています<sup>[1]</sup>。</p>
{f('fig1','白いテーブルに、血糖測定器、歯ブラシ、歯間ブラシ、水色のポーチが並んだ写真','血糖値と歯ぐき、両方を見ていくことが大切です。')}
<div class="cards">
<article class="card"><h3>糖尿病 → 歯周病</h3><p>血糖値が高いと、体が細菌と戦う力が弱まります。歯ぐきの炎症が治りにくくなります。</p></article>
<article class="card"><h3>歯周病 → 糖尿病</h3><p>歯ぐきの炎症から出る物質が、血糖値を下げるインスリンのはたらきをじゃまします。</p></article>
</div>
<p>つまり、片方を放っておくと、もう片方も悪くなりやすいのです。</p>

<h2>歯周病を治すと、糖尿病はよくなりますか？</h2>
<p>よくなる可能性があります。歯周病の治療で、<b>HbA1c（ヘモグロビン・エーワンシー）</b>が下がったという研究があります。</p>
<p>HbA1cは、ここ1〜2か月の血糖値の平均を表す数字です。</p>
<table class="info"><colgroup><col style="width:34%"><col style="width:66%"></colgroup>
<thead><tr><th>治療後の時期</th><th>HbA1cの変化</th></tr></thead><tbody>
<tr><th scope="row">3〜4か月後</th><td>約0.4ポイント低下（30の研究、約2,400人）</td></tr>
<tr><th scope="row">12か月後</th><td>約0.5ポイント低下（1つの研究、264人）</td></tr>
</tbody></table>
<p>これは、たくさんの研究をまとめた分析の結果です<sup>[2]</sup>。歯周病の治療だけで糖尿病が治るわけではありません。ただ、糖尿病の薬を1種類足したときに近い変化とも言われます<sup>[1]</sup>。</p>

<h2>歯周病専門医は、どう考えていますか？</h2>
<p>歯周病は細菌の感染症です。同時に、<b>生活習慣病の一種</b>だと考えています。</p>
{voice('歯周病は、毎日の歯みがきという生活習慣が足りないところから起こります。糖尿病と歯周病、どちらを治すときも生活習慣を見直すことになります。だから、歯周病を治すと糖尿病がよくなり、糖尿病がよくなると歯周病もよくなる。そんな流れもあると考えています。')}
<p>もちろん、炎症を起こす物質が減るという体のしくみもあります。それに加えて、生活習慣の見直しが両方に効く、という考え方です。</p>

<h2>どんな生活習慣を見直せばいいですか？</h2>
<p>口の中と体の両方に効くことから始めましょう。</p>
{f('fig2','洗面台で、歯ブラシを持ちながら歯間ブラシを手に取ろうとしている手元の写真','歯ブラシに、歯間ブラシかフロスを足すのが基本です。')}
{steps([('歯と歯のあいだも掃除する','歯ブラシだけでは、歯のあいだの汚れは半分ほどしか取れません。歯間ブラシかフロスを足します。'),('間食をだらだら続けない','食べる回数が多いと、血糖値も口の中の環境も乱れます。'),('たばこをやめる','たばこは、歯周病と糖尿病の両方を悪くします。'),('歯科と内科の両方に通う','歯科医院で「糖尿病です」と伝えると、治療の進め方を合わせてもらえます。')])}
<p>歯間ブラシの選び方は<a href="/interdental-brush/">歯間ブラシの選び方</a>で紹介しています。</p>

{today(['歯ブラシのあとに、歯間ブラシかフロスを1回使う','糖尿病がある人は、歯科医院で歯ぐきの検査を受ける','歯周病がある人は、健康診断で血糖値を確かめる'])}
{consult('歯ぐきから血が出る、歯ぐきが腫れる、歯がぐらぐらする。こんな症状があれば歯科医院へ。糖尿病の人は、治療中であることと、最近のHbA1cの数字を伝えてください。')}

{refs(['Sanz M, Ceriello A, Buysschaert M, et al. Scientific evidence on the links between periodontal diseases and diabetes: Consensus report and guidelines of the joint workshop on periodontal diseases and diabetes by the International Diabetes Federation and the European Federation of Periodontology. J Clin Periodontol. 2018;45(2):138-149.','Simpson TC, Clarkson JE, Worthington HV, et al. Treatment of periodontitis for glycaemic control in people with diabetes mellitus. Cochrane Database Syst Rev. 2022;4:CD004714.'])}
'''
