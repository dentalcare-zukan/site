# 記事71：がん治療中・治療後の疲れやすさ
from parts import *
SLUG = '/fatigue-during-cancer-treatment/'
PFX = 'fatigue'
CAT = 'がん治療と口のケア'
TITLE = 'がん治療で、なぜこんなに疲れる？｜放射線・抗がん剤の疲れと、回復を早める過ごし方'
DESC = 'がんの治療中や治療後は、休んでもとれない強い疲れが続くことがあります。疲れの原因と、いちばん効果があるとされる軽い運動、首の放射線のあとに確かめたい甲状腺の検査を、治療を受けた歯周病専門医がまとめました。'
DATE = '2026年12月17日'
ISO = '2026-12-17'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','午後の光が差すリビングのソファで、男性がクッションにもたれて目を閉じ休んでいる写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['がんの治療中・治療後は、<b>休んでもとれない疲れ</b>が続くことがよくあります','疲れを減らす方法で、もっとも効果が確かめられているのは<b>軽い運動</b>です','首に放射線を当てた人は、<b>甲状腺の検査</b>も受けておきましょう'])}

<p>がんの治療中は、少し動いただけでぐったり疲れることがあります。</p>
<p>私も放射線治療中、すぐに疲れるようになりました。</p>
<p>この記事では、疲れの原因と、回復を早める過ごし方を紹介します。</p>

<h2>ふつうの疲れと、何がちがいますか？</h2>
<p>がん治療の疲れは、<b>寝ても休んでも、すっきりとれない</b>のが特徴です。</p>
<p>「がん関連倦怠感」と呼ばれ、治療を受ける人の多くが経験します。</p>
{voice('放射線治療中、すぐに疲れるようになりました。「なんでこんなに疲れやすいの？赤血球が減ってる？」と、何度も調べました。')}

<h2>なぜ、こんなに疲れるのですか？</h2>
<p>原因はいくつも重なっています。</p>
<table class="info"><colgroup><col style="width:34%"><col style="width:66%"></colgroup>
<thead><tr><th>原因</th><th>しくみ</th></tr></thead><tbody>
<tr><th scope="row">組織の修復</th><td>放射線や抗がん剤で傷んだ細胞を治すため、体が多くのエネルギーを使う</td></tr>
<tr><th scope="row">貧血</th><td>抗がん剤で赤血球が減り、体に酸素が届きにくくなる</td></tr>
<tr><th scope="row">栄養不足</th><td>口やのどが痛く、食べる量が減る</td></tr>
<tr><th scope="row">睡眠</th><td>痛みや痰、不安で眠りが浅くなる</td></tr>
<tr><th scope="row">甲状腺</th><td>首の放射線で甲状腺の働きが落ち、だるさが出ることがある</td></tr>
</tbody></table>
<p>貧血や甲状腺は、<b>血液検査で分かり、治療できる</b>原因です。</p>
<p>疲れが強いときは「治療だから仕方ない」と決めつけず、主治医に伝えましょう。</p>
{f('fig1','朝の公園の並木道を、ゆったりした服装の男性がゆっくり歩いている後ろ姿の写真','無理のない散歩から始めましょう。')}

<h2>疲れを減らすには、何がいちばん効きますか？</h2>
<p>答えは、意外にも<b>軽い運動</b>です。</p>
<p>研究をまとめた解析では、運動は薬よりも疲れを減らす効果が大きいと報告されています<sup>[1]</sup>。</p>
<div class="cards">
<article class="card"><h3>散歩</h3><p>1日10分からでよいので、毎日続けます。調子のよい日に少し延ばします。</p></article>
<article class="card"><h3>短い昼寝</h3><p>昼寝は30分以内に。長く寝ると、夜の眠りが浅くなります。</p></article>
<article class="card"><h3>記録する</h3><p>歩数や睡眠を記録すると、調子の波と回復の手ごたえが見えてきます。</p></article>
</div>
<p>{plink('Fitbit Inspire 3','https://item.rakuten.co.jp/book/17271717/')}は、歩数と睡眠を自動で記録できる軽い活動量計です。</p>
<p>数字で回復が見えると、「昨日より少し歩けた」という小さな手ごたえになります。</p>
{tip('熱がある日、貧血が強い日、白血球が少ない時期は、運動を休みます。どれくらい動いてよいかは主治医に確認しましょう。','運動の前に')}

<h2>首に放射線を当てた人が、確かめておくことは？</h2>
<p>首の放射線のあとは、<b>甲状腺の働きが落ちる</b>ことがあります。</p>
<p>研究をまとめた報告では、およそ<b>3〜4割</b>の人に起こるとされています<sup>[2]</sup>。</p>
<p>治療から数か月〜数年たって起こることもあります。定期的に血液検査で確かめてもらいましょう。</p>
{f('fig2','明るい診察室で、医師が男性に検査結果の用紙を見せながら説明している様子の写真','疲れが続くときは、血液検査で原因を確かめてもらいましょう。')}

<h2>この記事で紹介した商品</h2>
{shop([('Fitbit Inspire 3','歩数・睡眠・心拍を記録できる軽い活動量計です。','https://item.rakuten.co.jp/book/17271717/'),('メイバランスMini','少量で栄養がとれる飲みものです。食べる量が少ないときに。','https://item.rakuten.co.jp/rakuten24/4902705042278/')])}

{today(['今日は家のまわりを10分だけ歩く','疲れの強さを、10点満点で毎日メモする','首に放射線を当てた人は、甲状腺の検査をしているか主治医に聞く'])}
{consult('急に疲れが強くなった、息切れや動悸がする、熱がある、むくみや寒がりが続く。こんなときは、治療を受けた病院に相談してください。')}

{refs(['Mustian KM, Alfano CM, Heckler C, et al. Comparison of pharmaceutical, psychological, and exercise treatments for cancer-related fatigue: a meta-analysis. JAMA Oncol. 2017;3(7):961-968.','Rooney MK, Andring LM, Corrigan KL, et al. Hypothyroidism following radiotherapy for head and neck cancer: a systematic review of the literature and opportunities to improve the therapeutic ratio. Cancers (Basel). 2023;15(17):4321.'])}
'''
