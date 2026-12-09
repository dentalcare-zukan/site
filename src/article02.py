# 記事2：フロスと歯間ブラシ、どっちを使う？
from parts import *
SLUG = '/floss-or-interdental-brush/'
PFX = 'floss'
CAT = '歯間ブラシ・フロス'
TITLE = 'フロスと歯間ブラシ、どっちを使う？｜答えは「すき間の広さ」で決まります'
DESC = 'デンタルフロスと歯間ブラシの使い分けを歯周病専門医が解説。歯間ブラシが入るすき間は歯間ブラシ、入らない狭いすき間はフロス。場所で使い分けます。'
DATE = '2026年12月9日'
ISO = '2026-12-09'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','洗面台に、糸巻きタイプのフロスとY字型のフロス、L字型の歯間ブラシが並んでいる写真',hero=True)}
{meta(DATE)}
{concl(['歯間ブラシが<b>入るすき間は歯間ブラシ</b>を使います','入らない<b>狭いすき間はフロス</b>を使います','どちらか1つに決めなくてOK。<b>場所で使い分け</b>ます'])}

<p>「フロスと歯間ブラシ、どっちがいいですか？」。診療室で、とてもよく聞かれる質問です。</p>
<p>答えは「すき間の広さで決める」です。読み終わるころには、どのすき間にどちらを使うかがわかります。</p>

<h2>どちらも必要なのはなぜ？</h2>
<p>歯ブラシの毛先は、歯と歯のあいだの奥までは届きません。そこを掃除するのが、フロスと歯間ブラシです。</p>
<p>歯ブラシだけより、すき間の掃除を足したほうが、歯ぐきの出血が少ないと報告されています<sup>[1]</sup>。</p>

<h2>結局、どっちがいいですか？</h2>
<p>すき間に入るなら、<b>歯間ブラシ</b>のほうが汚れを落としやすいとされています。研究をまとめた分析でも、出血を減らす効果は歯間ブラシが上位でした<sup>[2][3]</sup>。</p>
<p>ただし、歯間ブラシは入らないすき間には使えません。歯と歯がぴったりくっついた場所は、フロスの出番です。</p>
{f('fig1','左は歯と歯がくっついた狭いすき間に糸のフロスが入るようす、右は歯ぐきの下に三角のすき間があり歯間ブラシが通るようすのイラスト','左：歯と歯がくっついた狭いすき間。糸のフロスなら入ります。右：歯ぐきの下にすき間がある場所。歯間ブラシが通ります。')}
<table class="info cmp"><colgroup><col style="width:28%"><col style="width:36%"><col style="width:36%"></colgroup>
<thead><tr><th>　</th><th>フロス</th><th>歯間ブラシ</th></tr></thead><tbody>
<tr><th scope="row">向く場所</th><td>狭いすき間</td><td>広いすき間</td></tr>
<tr><th scope="row">落とす力</th><td>ふつう</td><td>高い</td></tr>
<tr><th scope="row">慣れ</th><td>少し必要</td><td>すぐ使える</td></tr>
</tbody></table>
<p>表のとおり、どちらにも得意な場所があります。広いところは歯間ブラシ、狭いところはフロスと覚えてください。</p>
{voice('歯ぐきが下がっていない方はフロス中心、すき間が広い方は歯間ブラシ中心。多くの方は、その中間で両方を使います。')}

<h2>自分のすき間は、どうやって見分けますか？</h2>
<p>いちばん細い歯間ブラシを、1か所ずつ通してみるのが簡単です。</p>
{steps([('細い歯間ブラシを通す','いちばん細いサイズを用意します。選び方は<a href="/interdental-brush/">歯間ブラシの選び方</a>で紹介しています。'),('入ったところは歯間ブラシ','力を入れずにすっと入るすき間は、歯間ブラシを使います。'),('入らないところはフロス','無理に押しこまず、そこはフロスに切りかえます。')])}
{tip('入らないすき間に歯間ブラシを押しこむと、歯ぐきを傷つけることがあります。きついと感じたら、フロスに切りかえてください。')}

<h2>フロスは、どれを選べばいいですか？</h2>
<p>フロスには、糸を自分で切って使う<b>糸巻きタイプ</b>と、持ち手がついた<b>ホルダータイプ</b>があります。</p>
{f('fig2','左から、糸巻きタイプのフロスのケース、F字型のホルダー、Y字型のホルダーを並べた写真','左から、糸巻きタイプ、F字型ホルダー、Y字型ホルダーです。')}
<table class="info"><colgroup><col style="width:34%"><col style="width:66%"></colgroup>
<thead><tr><th>タイプ</th><th>こんな人に</th></tr></thead><tbody>
<tr><th scope="row">Y字型</th><td>はじめての人。奥歯にも届きやすい</td></tr>
<tr><th scope="row">F字型</th><td>前歯を中心に使う人</td></tr>
<tr><th scope="row">糸巻き</th><td>慣れた人。1回分が安く、すき間ごとに新しい糸を使える</td></tr>
</tbody></table>
<p>はじめてなら、<b>Y字型のホルダー</b>がおすすめです。歯間ブラシをL字型でそろえるのと同じで、1本で前歯から奥歯まで使えます。</p>
<p>糸には、ワックスつきとワックスなしがあります。引っかかりやすい人は、すべりのよいワックスつきから始めてください。</p>

<h2>フロスの正しい使い方は？</h2>
<p>フロスは「すき間に入れて終わり」ではありません。<b>歯の側面をこする</b>のが大切です。</p>
{f('fig3','フロスを片方の歯の側面に巻きつけるように沿わせ、上下に動かしているイラスト','フロスを片方の歯の側面に沿わせて、上下に2〜3回こすります。反対側の歯も同じようにします。')}
{steps([('ゆっくり入れる','小さく前後に動かしながら入れます。勢いよく押しこむと、歯ぐきに当たって痛みます。'),('歯の側面に沿わせる','片方の歯に巻きつけるように沿わせ、歯ぐきの少し下から上へ2〜3回こすります。'),('反対の歯も同じように','1つのすき間で、手前の歯と奥の歯の2面をこすります。'),('1日1回、夜に','歯みがきの前でも後でもかまいません。続けやすいほうで大丈夫です。')])}

<h2>使ってみて困ったときは？</h2>
<p>よくある3つのお悩みと、その対処をまとめました。</p>
<table class="info"><colgroup><col style="width:38%"><col style="width:62%"></colgroup>
<thead><tr><th>こんなとき</th><th>どうする？</th></tr></thead><tbody>
<tr><th scope="row">フロスが<br>切れる</th><td>詰め物のふちが欠けていることがあります。歯科医院で見てもらいましょう</td></tr>
<tr><th scope="row">食べ物が<br>はさまる</th><td>すき間が広くなっている合図かもしれません。歯間ブラシを試します</td></tr>
<tr><th scope="row">血が出る</th><td>やさしく続けてOK。2週間たっても続くなら歯科医院へ</td></tr>
</tbody></table>
<p>使いはじめの出血は、歯ぐきに炎症があるサインのことが多いです。毎日やさしく掃除すると、少しずつ減っていくことが期待できます。</p>

{today(['いちばん細い歯間ブラシと、Y字型のフロスを1つずつ用意する','今夜、歯間ブラシが入るか1か所ずつ試す','入らなかったすき間だけ、フロスを使う'])}
{consult('出血が2週間以上続く、いつも同じ場所に食べ物がはさまる、フロスが同じところで切れる。こんなときは、歯ぐきの病気やむし歯が隠れていることがあります。かかりつけの歯科医院で確認してもらいましょう。')}

{refs(['Worthington HV, MacDonald L, Poklepovic Pericic T, et al. Home use of interdental cleaning devices, in addition to toothbrushing, for preventing and controlling periodontal diseases and dental caries. Cochrane Database Syst Rev. 2019;4:CD012018.','Kotsakis GA, Lian Q, Ioannou AL, Michalowicz BS, John MT, Chu H. A network meta-analysis of interproximal oral hygiene methods in the reduction of clinical indices of inflammation. J Periodontol. 2018;89(5):558-570.','Sälzer S, Slot DE, Van der Weijden FA, Dörfer CE. Efficacy of inter-dental mechanical plaque control in managing gingivitis – a meta-review. J Clin Periodontol. 2015;42 Suppl 16:S92-S105.'])}
'''
