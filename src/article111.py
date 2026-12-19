# 記事111：夜中に口が乾く
from parts import *
SLUG = '/dry-mouth-at-night/'
PFX = 'nightdry'
CAT = '舌・入れ歯・マウスピース'
TITLE = '夜中に口が乾いて目がさめる｜原因と寝る前にできる対策を歯周病専門医がまとめました'
DESC = '夜中に口がカラカラに乾いて目がさめる。原因は口呼吸、部屋の乾燥、薬、年齢、放射線治療などさまざまです。寝る前にできる対策と、役立つ道具を、放射線治療で唾液がへった経験のある歯周病専門医がまとめました。'
DATE = '2026年12月19日'
ISO = '2026-12-19'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','夜の寝室のベッドサイドテーブルに、水の入ったボトルと小さな加湿器が置かれ、やわらかな明かりがともる写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['夜中の口の乾きは、<b>口呼吸・部屋の乾燥・薬</b>などが原因です','寝ているあいだは、<b>だ液がもともと少なく</b>なります','<b>保湿ジェル・加湿・枕元の水</b>の3つで、楽になることが多いです'])}

<p>夜中に口がカラカラになって、目がさめる。朝起きると、口の中がネバネバする。</p>
<p>こうした悩みは、とてもよくあります。</p>
{voice('放射線治療のあとは、口がよく乾きました。夜中に水分をどうとればいいのか、悩みました。')}

<h2>なぜ、夜中に口が乾くのですか？</h2>
<p>寝ているあいだは、<b>だ液がもともと少なく</b>なります。そこに、ほかの原因が重なると乾きやすくなります<sup>[1]</sup>。</p>
<div class="cards">
<article class="card"><h3>口呼吸</h3><p>口を開けて寝ると、だ液がどんどん蒸発します。</p></article>
<article class="card"><h3>部屋の乾燥</h3><p>冬やエアコンを使う季節は、空気が乾きます。</p></article>
<article class="card"><h3>薬・年齢・治療</h3><p>薬の副作用や年齢、放射線治療でだ液がへります。</p></article>
</div>
{f('fig1','夜明け前の薄暗い寝室で、男性がベッドの上で起き上がっている写真','夜中に目がさめるほど乾くこともあります。')}

<h2>寝る前に、何をすればいいですか？</h2>
<p>寝る前の準備で、夜中の乾きは楽になります。</p>
{steps([('部屋を加湿する','湿度50〜60%を目安に、加湿器を使います。'),('保湿ジェルをぬる','舌や頬の内側に、うすくのばします。'),('枕元に水を置く','目がさめたら、少しだけ口をしめらせます。'),('口を閉じて寝る','口呼吸がある人は、口閉じテープも1つの方法です。')])}
<p>保湿ジェルは、{plink('コンクール マウスジェル','https://item.rakuten.co.jp/2023liac/welconcl-2639-1167/')}のような、口の中用のものを使います。のびがよく、寝る前に使いやすいです。</p>
<p>部屋が乾くときは、{plink('スチーム式の加湿器','https://item.rakuten.co.jp/yoshiidenki/zccn-stm/')}が手軽です。口呼吸については、<a href="/mouth-tape/">口閉じテープ</a>の記事で紹介しています。</p>

<h2>夜中に目がさめたら、どう水分をとりますか？</h2>
<p>夜中は、<b>少しずつ口をしめらせる</b>のがコツです。一気にたくさん飲むと、トイレで何度も起きることになります。</p>
<table class="info"><colgroup><col style="width:32%"><col style="width:68%"></colgroup>
<thead><tr><th>方法</th><th>やり方</th></tr></thead><tbody>
<tr><th scope="row">ひと口の水</th><td>口にふくんで、口の中全体をしめらせる</td></tr>
<tr><th scope="row">保湿ジェル</th><td>ぬり直すと、乾きがしばらくおさまる</td></tr>
<tr><th scope="row">とろみのある水</th><td>飲みこみにくい人は、むせにくい</td></tr>
</tbody></table>
<p>のどの治療のあとなどで<b>むせやすい人</b>は、とろみをつけると安心です。とろみ剤は、<a href="/thickener-choice/">とろみ剤の選び方</a>で紹介しています。</p>
{tip('甘い飲み物やスポーツドリンクを夜中にちびちび飲むと、だ液が少ない口では、むし歯になりやすくなります。夜中は水か、お茶にしましょう。','夜中は水かお茶で')}
{f('fig2','ベッドサイドテーブルの上で、男性の手が小さなチューブから保湿ジェルを指先に出している手元の写真','寝る前に、保湿ジェルをうすくのばします。')}
<p>放射線治療による口の乾きは、<a href="/radiation-dry-mouth/">放射線治療のあと、口が乾く・唾液がネバネバする</a>で紹介しています。</p>

<h2>この記事で紹介した商品</h2>
{shop([('コンクール マウスジェル','口の中用の保湿ジェル。寝る前に舌や頬の内側にのばす。','https://item.rakuten.co.jp/2023liac/welconcl-2639-1167/'),('スチーム式加湿器','寝室の乾燥をふせぐ。湿度50〜60%を目安に。','https://item.rakuten.co.jp/yoshiidenki/zccn-stm/')])}

{today(['寝室の湿度を、湿度計で確かめる','寝る前に、保湿ジェルをうすくぬる','枕元に、水かお茶のボトルを置く'])}
{consult('昼も口が乾く、目も乾く、飲みこみにくい、むし歯が急にふえた。こんなときは、ほかの病気や薬の影響のこともあります。歯科医院や内科で相談してください。')}

{refs(['Plemons JM, Al-Hashimi I, Marek CL; American Dental Association Council on Scientific Affairs. Managing xerostomia and salivary gland hypofunction: executive summary of a report from the American Dental Association Council on Scientific Affairs. J Am Dent Assoc. 2014;145(8):867-873.'])}
'''
