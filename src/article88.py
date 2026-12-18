# 記事88：オーラリング・Apple Watch・体組成計
from parts import *
SLUG = '/oura-apple-watch-withings/'
PFX = 'gadget'
CAT = 'がん治療と口のケア'
TITLE = 'オーラリング・Apple Watch・体組成計で何が分かる？｜がん治療後に3つを使い分ける歯周病専門医の記録'
DESC = 'がん治療のあと、体の回復を数字で見たくて、オーラリング・Apple Watch・体組成計の3つを使っています。それぞれで分かること、分からないこと、使い分けのコツを、歯周病専門医がまとめました。'
DATE = '2026年12月18日'
ISO = '2026-12-18'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','朝の光が入るベッドサイドのテーブルに、指輪型のスマートリングと腕時計型のスマートウォッチが並べて置かれている写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['<b>オーラリングは睡眠と回復</b>、<b>Apple Watchは運動と心肺機能</b>、<b>体組成計は筋肉と体重</b>を見る道具です','3つともiPhoneのヘルスケアアプリにまとめられます','数字は<b>毎日の変化を見るもの</b>で、病気の診断はできません'])}

<p>治療が終わると、「体はどこまで戻ったのか」が気になります。</p>
<p>私は、回復を数字で見るために、3つの道具を使い分けています。</p>
<p>この記事では、それぞれで分かることと、使い分けのコツを紹介します。</p>
{voice('オーラリング、Apple Watch、体組成計の3つで、体の状態を見ることにしました。オーラリングは、いまも毎日つけています。')}

<h2>3つの道具で、何が分かりますか？</h2>
<table class="info"><colgroup><col style="width:28%"><col style="width:36%"><col style="width:36%"></colgroup>
<thead><tr><th>道具</th><th>得意なこと</th><th>苦手なこと</th></tr></thead><tbody>
<tr><th scope="row">オーラリング</th><td>睡眠、夜の心拍数、HRV、皮ふ温の変化</td><td>運動中の細かい記録、画面での通知</td></tr>
<tr><th scope="row">Apple Watch</th><td>運動、VO2max、心拍数、心電図</td><td>電池が1〜2日。寝ている間につけにくい</td></tr>
<tr><th scope="row">体組成計</th><td>体重、筋肉量、体脂肪</td><td>1日1回しか測れない。数字は目安</td></tr>
</tbody></table>
<p>1つで全部をまかなう道具はありません。<b>得意なことを組み合わせる</b>のがコツです。</p>
<p>3つとも、iPhoneの「ヘルスケア」アプリにデータをまとめられます。</p>

<h2>オーラリングは、何がいいのですか？</h2>
<p>{plink('オーラリング','https://item.rakuten.co.jp/ouraring/or5_silver/')}は、指にはめる指輪型の端末です。寝ているあいだもじゃまになりません。</p>
<p>睡眠の深さや、夜の心拍数、<b>HRV（心拍のゆらぎ）</b>、皮ふの温度の変化を記録します。睡眠の判定は、検査室での測定とかなり近いことが報告されています<sup>[1]</sup>。</p>
<p>朝、「今日は回復しているか」を数字で教えてくれるので、運動するか休むかを決める目安になります。</p>
{f('fig1','朝のベッドの上で、男性の手の指にマットな黒い指輪型のスマートリングがはめられている手元のアップ写真','寝るときも外さずにすむのが、指輪型のいちばんの利点です。')}

<h2>Apple Watchは、何に使いますか？</h2>
<p>{plink('Apple Watch','https://item.rakuten.co.jp/rakutenmobile-store/apple-watch-s11_zkst2520bk/')}は、<b>運動中の記録</b>が得意です。歩いた距離、心拍数、VO2max（持久力の目安）が分かります。</p>
{voice('Apple WatchのVO2maxは、いつも平均より下でした。それが、体力を戻す運動を始めるきっかけになりました。')}
<p>運動のくわしい方法は、<a href="/hiit-walking-after-cancer-treatment/">がん治療で落ちた体力と筋肉を戻す</a>で紹介しています。</p>

<h2>体組成計は、なぜ必要ですか？</h2>
<p>治療中は、体重と一緒に<b>筋肉も落ちます</b>。体重だけ見ていると、筋肉が減ったことに気づけません。</p>
<p>{plink('Withings Body Comp','https://item.rakuten.co.jp/trend-tech/3700546708541/')}のような体組成計なら、筋肉量や体脂肪も記録でき、家族それぞれのiPhoneに分けて保存できます。</p>
{f('fig2','明るい洗面所の床に置かれた、薄いガラスの体組成計と、そばに置かれたスマートフォンの写真','毎朝、同じ時間に乗るのがコツです。')}

<h2>数字で分からないことは、ありますか？</h2>
<p>あります。たとえば、<b>ストレス</b>は心拍数やHRVからおおよそ推測しているだけです。</p>
{voice('心拍数だけでは、ストレスは測れないと思っています。たとえば、胃が痛くなる瞬間があっても、心拍数には出てきません。')}
<p>数字は、毎日の<b>変化を見るためのもの</b>です。いつもと違う数字が続くときは、自分の体の感じ方と合わせて考えましょう。</p>
{tip('これらの端末は、病気の診断には使えません。体調が悪いときは、数字にかかわらず医療機関に相談してください。','診断はできません')}

<h2>この記事で紹介した商品</h2>
{shop([('オーラリング','指にはめて、睡眠・心拍・皮ふ温を記録するスマートリング。','https://item.rakuten.co.jp/ouraring/or5_silver/'),('Apple Watch Series 11','運動、心拍数、VO2maxの記録に。iPhoneとの相性がいちばんです。','https://item.rakuten.co.jp/rakutenmobile-store/apple-watch-s11_zkst2520bk/'),('Withings Body Comp','筋肉量や体脂肪も測れる体組成計。iPhoneと連携できます。','https://item.rakuten.co.jp/trend-tech/3700546708541/')])}

{today(['いま使っている端末で、何が測れているか確かめる','iPhoneのヘルスケアアプリに、データをまとめる','体重だけでなく、筋肉量も記録してみる'])}
{consult('数字にかかわらず、息切れ・めまい・胸の痛み・急な体重の減少があるときは、主治医に相談してください。')}

{refs(['Altini M, Kinnunen H. The Promise of Sleep: A Multi-Sensor Approach for Accurate Sleep Stage Detection Using the Oura Ring. Sensors. 2021;21(13):4302.'])}
'''
