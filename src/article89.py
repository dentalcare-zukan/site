# 記事89：家庭用血圧計
from parts import *
SLUG = '/home-blood-pressure-monitor/'
PFX = 'bp'
CAT = 'がん治療と口のケア'
TITLE = '血圧は毎日測るべき？｜家庭用血圧計の選び方と、歯周病との意外な関係'
DESC = 'がん治療のあと、血圧が116／72から84／62まで下がった歯周病専門医が、家庭で血圧を測る意味と、続けやすい血圧計の選び方をまとめました。歯周病と高血圧の関係も紹介します。'
DATE = '2026年12月18日'
ISO = '2026-12-18'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','朝の明るいダイニングテーブルで、男性が上腕にカフを巻いて家庭用血圧計で血圧を測っている写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['病院で測る血圧より、<b>家で測る血圧</b>のほうが体の状態をよく表します','選ぶなら<b>上腕にカフを巻くタイプ</b>。スマホと連携できると続けやすいです','歯周病がある人は、<b>高血圧になりやすい</b>ことも分かっています'])}

<p>血圧は、病院で測ると緊張して高く出ることがあります。</p>
<p>だからこそ、<b>家で、毎日同じ条件で測る</b>ことに意味があります。</p>
<p>この記事では、家庭用血圧計の選び方と、歯周病との関係を紹介します。</p>

<h2>なぜ、家で血圧を測るのですか？</h2>
<p>日本の高血圧のガイドラインでは、<b>家庭で測った血圧</b>を、診察室の血圧より重視しています<sup>[1]</sup>。</p>
<p>家庭血圧は、朝と夜に、同じ条件で測ります。</p>
{steps([('朝','起きて1時間以内、トイレのあと、朝食や薬の前に。'),('夜','寝る前に。お風呂や飲酒の直後はさけます。'),('すわって1〜2分','背もたれのあるいすにすわり、落ちついてから測ります。'),('記録する','1回ごとに記録し、数日分の平均で見ます。')])}

<h2>血圧が下がりすぎることもありますか？</h2>
<p>あります。高血圧ばかりが注目されますが、<b>低すぎる血圧</b>も立ちくらみの原因になります。</p>
{voice('治療前の血圧は116／72でしたが、治療後は84／62まで下がり、立ちくらみもありました。Apple Watchで血圧は測れないのか、毎日測る必要はあるのか、何度も調べました。')}
<p>治療で食事がとれない時期や、筋肉が落ちたときは、血圧が下がりやすくなります。</p>
<p>上がっても下がっても、<b>毎日の数字があれば</b>主治医に正確に伝えられます。</p>
{f('fig1','明るいリビングのソファの横で、男性がソファにつかまりながら額に手をあて、立ちくらみをこらえている写真','立ちくらみが続くときは、血圧を記録して主治医に見せましょう。')}

<h2>どんな血圧計を選べばいいですか？</h2>
<table class="info"><colgroup><col style="width:30%"><col style="width:35%"><col style="width:35%"></colgroup>
<thead><tr><th>タイプ</th><th>よいところ</th><th>気をつけること</th></tr></thead><tbody>
<tr><th scope="row">上腕式</th><td>いちばん正確。ガイドラインでもすすめられている</td><td>カフを巻く手間がある</td></tr>
<tr><th scope="row">手首式</th><td>小さく、持ち運びやすい</td><td>手の高さで数字が変わりやすい</td></tr>
<tr><th scope="row">カフなし</th><td>腕時計や指輪でいつでも測れる</td><td>正確さの確認がまだ十分ではない<sup>[2]</sup></td></tr>
</tbody></table>
<p>家で毎日測るなら、<b>上腕式</b>を選びましょう。</p>
<p>{plink('オムロン 上腕式血圧計 HCR-7502T','https://item.rakuten.co.jp/life-rhythm/hcr-750at/')}は、スマホのアプリに自動で記録が送られるので、ノートに書く手間がありません。</p>
{tip('腕時計や指輪で測るカフなしの血圧計は、便利ですが、診断や薬の調整には上腕式の数字を使ってください。','カフなしの端末')}

<h2>歯周病と血圧は、関係ありますか？</h2>
<p>あります。歯周病がある人は、<b>高血圧になりやすい</b>ことが、多くの研究をまとめた解析で示されています<sup>[3]</sup>。</p>
<p>歯ぐきの炎症が、血管にも影響すると考えられています。歯周病の治療で血圧が下がったという報告もあります。</p>
{f('fig2','明るい洗面台の前で、男性が鏡に向かって歯ブラシで丁寧に歯をみがいている横顔の写真','歯ぐきのケアは、血管のケアにもつながります。')}

<h2>この記事で紹介した商品</h2>
{shop([('オムロン 上腕式血圧計 HCR-7502T','上腕式で正確。スマホのアプリに自動で記録できます。','https://item.rakuten.co.jp/life-rhythm/hcr-750at/'),('Apple Watch Series 11','心拍数や運動の記録に。血圧の測定は上腕式と組み合わせましょう。','https://item.rakuten.co.jp/rakutenmobile-store/apple-watch-s11_zkst2520bk/')])}

{today(['今夜、寝る前にすわって1回測ってみる','1週間、朝と夜に記録してみる','歯ぐきから血が出るなら、歯科医院に相談する'])}
{consult('上の血圧が135以上（家庭血圧）が続く、立ちくらみで倒れそうになる、胸の痛みや息切れがある。こんなときは内科や主治医に相談してください。')}

{refs(['Umemura S, Arima H, Arima S, et al. The Japanese Society of Hypertension Guidelines for the Management of Hypertension (JSH 2019). Hypertens Res. 2019;42(9):1235-1481.','Stergiou GS, Avolio AP, Palatini P, et al. European Society of Hypertension recommendations for the validation of cuffless blood pressure measuring devices: European Society of Hypertension Working Group on Blood Pressure Monitoring and Cardiovascular Variability. J Hypertens. 2023;41(12):2074-2087.','Muñoz Aguilera E, Suvan J, Buti J, et al. Periodontitis is associated with hypertension: a systematic review and meta-analysis. Cardiovasc Res. 2020;116(1):28-39.'])}
'''
