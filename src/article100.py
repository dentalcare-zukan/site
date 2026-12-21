# 記事100：歯周病を防ぐ毎日のセルフケア 完全ガイド
from parts import *
SLUG = '/daily-oral-care-guide/'
PFX = 'dailyguide'
CAT = '歯ブラシ・電動歯ブラシ'
TITLE = '歯周病を防ぐ毎日のセルフケア 完全ガイド｜朝・夜・3か月ごとにすること'
DESC = '歯周病は、毎日のセルフケアと定期的な歯科検診で防げる病気です。朝・夜にすること、3か月ごとにすること、年に1回見直すことを、歯周病専門医が1ページにまとめました。'
DATE = '2026年12月18日'
MOD = '2026-12-21'
ISO = '2026-12-18'

def C(h,p,u): return f'<article class="card"><h3><a href="{u}">{h}</a></h3><p>{p}</p></article>'

def body():
    f = lambda n, alt, cap=None, hero=False: fig(SLUG, PFX, n, alt, cap, hero)
    return f'''
{f('hero','朝の光が差しこむ明るい洗面所で、白い洗面台の上に歯ブラシを立てたコップとタオルが置かれている写真',hero=True)}
{meta(DATE)}
{pr()}
{concl(['歯周病は、日本の大人の多くがかかえている病気です。でも、<b>毎日のケアで防げます</b>','いちばん大切なのは<b>夜</b>。寝る前に、歯と歯のあいだまでていねいに','<b>3〜4か月ごと</b>の歯科検診で、自分では取れない歯石を取ってもらいます'])}

<p>歯周病は、痛みがないまま進む病気です。気づいたときには、歯ぐきや骨が下がっていることもあります。</p>
<p>でも、<b>毎日のセルフケアと定期検診</b>で、多くは防ぐことができます。</p>
<p>このページでは、このサイトの記事をもとに、毎日すること・定期的にすることを1ページにまとめました。</p>

<h2>朝は、何をすればいいですか？</h2>
<p>朝は、寝ているあいだに増えた細菌を減らす時間です。<b>短くても、毎日</b>続けましょう。</p>
{steps([('歯ブラシ','全体をていねいに2〜3分。電動歯ブラシなら、1本ずつ当てていきます。'),('舌ブラシ','口臭が気になる人は、舌を奥から手前へ軽く2〜3回。'),('うがい','フッ素入りの歯みがき粉を使ったら、うがいは少なめの水で1回だけ。')])}
<p>くわしくは<a href="/when-to-brush/">歯みがきのタイミング</a>と<a href="/tongue-brush/">舌ブラシ</a>で紹介しています。</p>

<h2>夜は、何をすればいいですか？</h2>
<p>1日でいちばん大切なのが、<b>寝る前のケア</b>です。寝ているあいだは唾液が減り、細菌が増えやすくなります。</p>
{steps([('歯間ブラシ・フロス','まず、歯と歯のあいだの汚れを落とします。'),('歯ブラシ','歯と歯ぐきのさかいめを、やさしくみがきます。'),('ワンタフトブラシ','奥歯の裏や、歯並びの悪いところを仕上げます。'),('舌ブラシ','最後に、舌の汚れを軽く落とします。')])}
<p>順番の理由は、<a href="/bedtime-routine/">寝る前のセルフケアの順番</a>でくわしく書いています。</p>
{f('fig1','夜のやわらかな照明の洗面所で、男性が鏡の前でフロスを使っている写真','寝る前は、歯と歯のあいだのケアから始めます。')}

<h2>3か月ごとに、何をしますか？</h2>
<p>歯石は、自分では取れません。<b>3〜4か月に1回</b>は歯科医院で、歯石の除去とチェックを受けましょう。</p>
<div class="cards">
{C('歯石は自分で取れる？','市販のスケーラーはおすすめしない理由。','/tartar-removal/')}
{C('歯周病は治る？','治療の流れと、治ったあとに続けること。','/periodontitis-treatment/')}
{C('歯ブラシの交換時期','目安は1か月。毛が開いたらすぐに。','/toothbrush-replacement/')}
</div>
<p>歯ブラシも、<b>1か月に1本</b>が交換の目安です。検診のたびに、歯ブラシや歯間ブラシのサイズが合っているか聞いてみましょう。</p>

<h2>自分の状態を、どう確かめますか？</h2>
<p>歯周病は、初めのうちは痛みがありません。<b>小さなサイン</b>を見のがさないことが大切です。</p>
<div class="cards">
{C('歯周病セルフチェック','歯みがきで血が出る、口臭、歯ぐきの腫れ。','/periodontitis-self-check/')}
{C('歯ぐきから血が出るときは？','痛みがなければ、まずはていねいなケアを。','/gum-bleeding/')}
{C('歯ぐきが下がるのは年のせい？','原因と、自分でできる予防。','/gum-recession/')}
</div>
{tip('歯周病は、糖尿病や心臓の病気とも関係しています。たばこを吸う人は、歯周病が進んでも血が出にくく、気づきにくいので注意が必要です。','全身とのつながり')}
<p>道具の選び方は、<a href="/recommended-oral-care-items/">歯周病専門医がすすめるセルフケア用品</a>にまとめています。</p>

<h2>悩みに合わせて、どの記事を読めばいいですか？</h2>
<p>毎日のケアの基本に加えて、<b>悩みや目的</b>ごとに記事を用意しています。気になるところから読んでください。</p>
<table class="info"><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<thead><tr><th>悩み</th><th>記事</th></tr></thead><tbody>
<tr><th scope="row">歯ぐき・歯周病</th><td><a href="/toothpaste-for-gums/">歯ぐきが気になる人の歯みがき粉の選び方</a><br><a href="/diabetes-periodontitis/">糖尿病と歯周病の関係</a><br><a href="/smoking-periodontitis/">たばこと歯周病</a><br><a href="/pregnancy-gum-care/">妊娠中の歯ぐきケア</a><br><a href="/gum-massage/">歯ぐきマッサージは効く？</a><br><a href="/probiotics-periodontitis/">乳酸菌サプリ（ロイテリ菌など）は歯周病に効く？</a></td></tr>
<tr><th scope="row">インプラント</th><td><a href="/implant-care/">インプラントのお手入れ道具</a><br><a href="/implant-longevity/">インプラントは何年もつ？</a><br><a href="/peri-implantitis-signs/">インプラント周囲炎のサイン</a></td></tr>
<tr><th scope="row">歯ブラシ</th><td><a href="/cheap-electric-toothbrush/">安い電動歯ブラシでも大丈夫？いくらから選ぶ？</a><br><a href="/replacement-brush-heads/">電動歯ブラシの替えブラシ、互換品でもいい？</a><br><a href="/orthodontic-care/">矯正中のお手入れ道具</a></td></tr>
<tr><th scope="row">子ども</th><td><a href="/kids-finishing-brushing/">子どもの仕上げみがきは何歳まで？</a><br><a href="/kids-toothbrush/">子どもの歯ブラシの選び方</a><br><a href="/kids-electric-toothbrush/">子ども用の電動歯ブラシ</a><br><a href="/kids-fluoride/">子どものフッ素</a></td></tr>
<tr><th scope="row">歯みがき粉・洗口液</th><td><a href="/sensitive-teeth-toothpaste/">知覚過敏の歯磨き粉、最強はどれ？成分の選び方</a><br><a href="/root-caries/">歯の根元のむし歯（根面う蝕）を防ぐには</a><br><a href="/mouthwash/">マウスウォッシュ（洗口液）の選び方</a><br><a href="/fluoride-adults/">大人にもフッ素は必要？</a><br><a href="/xylitol-gum/">キシリトールガムは効く？</a><br><a href="/water-flosser/">ウォーターフロス（口腔洗浄器）は必要？</a></td></tr>
<tr><th scope="row">白い歯</th><td><a href="/whitening-toothpaste/">ホワイトニング歯みがき粉は効く？</a><br><a href="/home-whitening-kit/">市販のホワイトニングキットは効く？</a><br><a href="/coffee-wine-stain/">コーヒー・ワインの着色を防ぐには</a></td></tr>
<tr><th scope="row">口臭・口の乾き</th><td><a href="/bad-breath/">口臭の原因とセルフチェック</a><br><a href="/dry-mouth/">口が乾く（ドライマウス）</a><br><a href="/dry-mouth-at-night/">夜中に口が乾いて目がさめる</a><br><a href="/mouth-tape/">寝るときの口閉じテープは効く？</a><br><a href="/mouth-ulcer/">口内炎のセルフケア</a></td></tr>
<tr><th scope="row">歯ぎしり・入れ歯</th><td><a href="/night-guard/">歯ぎしり用マウスピースは市販でいい？おすすめの選び方</a><br><a href="/daytime-clenching/">日中の食いしばり</a><br><a href="/denture-cleaning/">入れ歯・マウスピースのお手入れ</a><br><a href="/denture-adhesive/">入れ歯安定剤は使っていい？</a><br><a href="/elderly-oral-care/">高齢の親の口のケア</a></td></tr>
</tbody></table>
<p>迷ったら、まずは歯間ブラシと歯ブラシの選び方から始めるのがおすすめです。</p>

<h2>専門医が毎日使っている道具は？</h2>
{voice('歯ブラシ、舌ブラシ、フロスはマストです。歯みがき粉は、スーパースマイルがマスト。')}
<p>これまでの話をまとめると、専門医の毎日の道具は次のとおりです。</p>
<table class="info"><colgroup><col style="width:30%"><col style="width:70%"></colgroup>
<thead><tr><th>道具</th><th>使い方</th></tr></thead><tbody>
<tr><th scope="row">歯ブラシ</th><td>Ciメディカルの700シリーズ（ふつう）。職場は手みがき、家は電動で交互に</td></tr>
<tr><th scope="row">舌ブラシ</th><td>毎日使う</td></tr>
<tr><th scope="row">フロス</th><td>毎日、夜と朝。昼も気になって使う</td></tr>
<tr><th scope="row">歯間ブラシ</th><td>基本は4S</td></tr>
<tr><th scope="row">歯みがき粉</th><td>スーパースマイル</td></tr>
<tr><th scope="row">キシリトールガム</th><td>毎日かむ</td></tr>
</tbody></table>
<p>みがく回数は、朝・昼・晩の3回です。歯ブラシは1か月に1回、交換しています。</p>
<h2>この記事で紹介した商品</h2>
{shop([('Ci 700 歯ブラシ（ふつう）', '歯周病専門医がふだん使っている歯ブラシです。', 'https://item.rakuten.co.jp/kzstore/4571195651699-10/'), ('W-1 PREMIUM 舌ブラシ', '日本製の舌ブラシです。細い繊維が舌の汚れをやさしくからめ取ります。', 'https://item.rakuten.co.jp/sg-line/shikien-sita-w1-premium-3/'), ('ソニッケアー','音波式の電動歯ブラシ。毎朝のケアを短い時間でむらなく。','https://item.rakuten.co.jp/philips-japan/hx4031-24/'),('TePe 歯間ブラシ','寝る前の、歯と歯のあいだのケアに。','https://item.rakuten.co.jp/iiha/24000182/'),('チェックアップ','フッ素入りの歯みがき粉。','https://item.rakuten.co.jp/iiha/22000361/')])}

{today(['今夜、歯ブラシの前に歯間ブラシかフロスを使う','歯ブラシの交換日をカレンダーに書く','3か月以上検診に行っていなければ、歯科医院を予約する'])}
{consult('歯ぐきの出血や腫れ、口臭、歯のぐらつきが気になるときは、歯周病専門医のいる歯科医院に相談してください。')}

{refs(['Chapple IL, Van der Weijden F, Doerfer C, et al. Primary prevention of periodontitis: managing gingivitis. J Clin Periodontol. 2015;42 Suppl 16:S71-S76.'])}
'''
