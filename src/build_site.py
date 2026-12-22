# sandbank.co.jp を患者さん向けセルフケアサイト「デンタルケア図鑑」に作り替える静的サイト生成
import os, json, shutil
import article01 as A1, article02 as A2, article03 as A3, article04 as A4, article05 as A5
import article06 as A6, article07 as A7, article08 as A8, article09 as A9, article10 as A10
import article11 as A11, article12 as A12, article13 as A13, article14 as A14, article15 as A15
import article16 as A16, article17 as A17, article18 as A18, article19 as A19, article20 as A20
import article21 as A21, article22 as A22, article23 as A23, article24 as A24, article25 as A25
import article26 as A26, article27 as A27, article28 as A28, article29 as A29, article30 as A30, article31 as A31
import article32 as A32, article33 as A33, article34 as A34, article35 as A35, article36 as A36
import article37 as A37, article38 as A38, article39 as A39, article40 as A40
import article41 as A41, article42 as A42, article43 as A43, article44 as A44, article45 as A45
import article46 as A46, article47 as A47, article48 as A48, article49 as A49, article50 as A50
import article51 as A51, article52 as A52, article53 as A53, article54 as A54, article55 as A55, article56 as A56, article57 as A57, article58 as A58, article59 as A59, article60 as A60, article61 as A61, article62 as A62, article63 as A63, article64 as A64, article65 as A65, article66 as A66, article67 as A67, article68 as A68, article69 as A69, article70 as A70, article71 as A71, article72 as A72, article73 as A73, article74 as A74, article75 as A75, article76 as A76, article77 as A77, article78 as A78, article79 as A79, article80 as A80, article81 as A81, article82 as A82, article83 as A83, article84 as A84, article85 as A85, article86 as A86, article87 as A87, article88 as A88, article89 as A89, article90 as A90, article91 as A91, article92 as A92, article93 as A93, article94 as A94, article95 as A95, article96 as A96, article97 as A97, article98 as A98, article99 as A99, article100 as A100, article101 as A101, article102 as A102, article103 as A103, article104 as A104, article105 as A105, article106 as A106, article107 as A107, article108 as A108, article109 as A109, article110 as A110, article111 as A111
A1.CAT = '歯間ブラシ・フロス'
MORE = [A2, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20, A21, A22, A23, A24, A25, A26, A27, A28, A29, A30, A31, A32, A33, A34, A35, A36, A37, A38, A39, A40, A41, A42, A43, A44, A45, A46, A47, A48, A49, A50, A51, A52, A53, A54, A55, A56, A57, A58, A59, A60, A61, A62, A63, A64, A65, A66, A67, A68, A69, A70, A71, A72, A73, A74, A75, A76, A77, A78, A79, A80, A81, A82, A83, A84, A85, A86, A87, A88, A89, A90, A91, A92, A93, A94, A95, A96, A97, A98, A99, A100, A101, A102, A103, A104, A105, A106, A107, A108, A109, A110, A111]
# アイキャッチ画像がそろっていない記事はまだ公開しない
MORE = [M for M in MORE if os.path.exists(os.path.join(os.path.dirname(__file__),'img',M.PFX+'-hero.webp')) and not getattr(M,'WAIT',False)]
PUB = {A1.SLUG} | {M.SLUG for M in MORE}
OUT = os.path.join(os.path.dirname(__file__), 'dist')
SITE = 'デンタルケア図鑑'
URL = 'https://sandbank.co.jp'
UPDATED = '2026年12月2日'

CSS = """
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:#F7F3EA;color:#13262E;font-family:'Noto Sans JP',sans-serif;font-size:16px;line-height:1.9}
img{max-width:100%;height:auto;display:block}
a{color:#1C7F78}a:hover{color:#0A4659}
h1,h2,h3{word-break:auto-phrase;text-wrap:balance;line-break:strict;margin:0}
p,li,td,th{word-break:auto-phrase;line-break:strict;text-wrap:wrap}
p{margin:0}
.wrap{max-width:1080px;margin:0 auto;padding:0 20px}
.narrow{max-width:760px;margin:0 auto;padding:0 20px}
header.site{border-bottom:1px solid #E4DBC8;background:#F7F3EA}
header.site .wrap{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px 24px;padding-top:18px;padding-bottom:18px}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none;color:#13262E}
.logo b{white-space:nowrap;font-family:'Shippori Mincho',serif;font-size:24px;font-weight:700;letter-spacing:.04em}
.logo small{white-space:nowrap;font-size:13px;color:#55666C;letter-spacing:.06em}
nav.main{display:flex;flex-wrap:wrap;gap:4px 22px;font-size:15px}
nav.main a{color:#13262E;text-decoration:none;padding:8px 0}
.hero{padding:48px 0 56px}
.hero .wrap{display:flex;flex-wrap:wrap;align-items:center;gap:40px}
.hero .txt{flex:1 1 420px;min-width:0;display:flex;flex-direction:column;gap:20px}
.hero h1{font-family:'Shippori Mincho',serif;font-size:38px;line-height:1.55;font-weight:700}
.hero .lead{font-size:17px;color:#34474E}
.hero figure{flex:0 1 380px;margin:0}
.hero figure img{border-radius:4px;aspect-ratio:4/5;object-fit:cover;width:100%}
.box{background:#FFFFFF;border:2px solid #0E5E78;border-radius:8px;padding:20px 22px}
.box ul,.page .box ul{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:10px}
.box li{display:flex;gap:10px;align-items:flex-start;font-size:16px}
.box li svg{flex:0 0 22px;margin-top:4px}
section.block{padding:56px 0}
section.alt{background:#EFE8D8}
.eyebrow{font-size:13px;letter-spacing:.14em;color:#55666C;margin-bottom:6px}
h2.sec{font-family:'Shippori Mincho',serif;font-size:28px;line-height:1.5;margin-bottom:12px}
.sec-lead{color:#34474E;margin-bottom:28px;font-size:16px}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:16px}
.card{background:#FFFFFF;border-radius:8px;padding:22px 20px;display:flex;flex-direction:column;gap:10px;border:1px solid #E4DBC8}
.card h3{font-size:18px;line-height:1.5}
.card p{font-size:15px;color:#34474E}
.list{display:flex;flex-direction:column;gap:12px;margin:0;padding:0;list-style:none}
.list li{background:#FFFFFF;border:1px solid #E4DBC8;border-radius:8px;padding:16px 18px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px 16px}
.list .t{font-size:16px;font-weight:500}
a.t{color:#0E5E78}
.badge.new{background:#0E5E78;color:#fff}
.badge{font-size:13px;color:#0E5E78;border:1px solid #0E5E78;border-radius:999px;padding:2px 12px;white-space:nowrap}
.writer{display:flex;flex-wrap:wrap;gap:20px;align-items:flex-start;background:#FFFFFF;border-radius:8px;padding:24px 22px;border:1px solid #E4DBC8}
.writer img{flex:0 0 96px}
.writer .w{flex:1 1 300px;min-width:0;display:flex;flex-direction:column;gap:10px}
.writer h3{font-size:18px}
.note{font-size:14px;color:#55666C}
.page h1{font-family:'Shippori Mincho',serif;font-size:30px;line-height:1.5;margin:40px 0 20px}
.page h2{font-size:20px;line-height:1.5;margin:36px 0 12px;padding-left:12px;border-left:4px solid #0E5E78}
.page p{margin:0 0 14px}.page .box p:last-child{margin-bottom:0}
.page ul,.page ol{margin:0 0 14px;padding-left:1.4em}
.page li{margin-bottom:6px}
table.info{width:100%;border-collapse:collapse;background:#FFFFFF;margin:8px 0 20px;table-layout:fixed}
table.info th{width:8em;text-align:center;font-weight:500;color:#34474E;background:#F2ECDF;padding:14px 10px;border:1px solid #E4DBC8;font-size:16px;white-space:nowrap;vertical-align:middle}
table.info td{padding:14px 14px;border:1px solid #E4DBC8;font-size:16px;text-align:center;vertical-align:middle}table.info td.tl{text-align:left}
footer.site{background:#13262E;color:#D9E2E4;padding:36px 0 40px;margin-top:64px}
footer.site nav{display:flex;flex-wrap:wrap;gap:8px 24px;font-size:14px;margin-bottom:16px}
footer.site a{color:#D9E2E4;text-decoration:none}
footer.site p{font-size:13px;color:#A9B8BC}
@media (max-width:600px){.logo{flex-direction:column;align-items:flex-start;gap:0}.logo b{font-size:22px}nav.main{gap:2px 18px}.hero h1{font-size:28px}h2.sec{font-size:24px}.page h1{font-size:25px}.hero{padding:32px 0 40px}section.block{padding:44px 0}}
"""

CSS += A1.CSS + '\n.rels{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:0 0 28px}.rel{display:flex;align-items:center;min-height:64px;background:#fff;border:1px solid #E4DBC8;border-left:4px solid #0E5E78;border-radius:8px;padding:10px 14px;color:#13262E!important;text-decoration:none!important;font-size:16px!important;line-height:1.6}.rel:hover{background:#E3EEF0}@media(max-width:600px){.rels{grid-template-columns:1fr}}\n.page .box.tip a,.page ol.steps a,.page .card a{color:#0E5E78;text-decoration:underline}\n' + '.page p.pr{font-size:13px!important;color:#55666C;background:#F2ECDF;border-radius:6px;padding:8px 12px;margin:0 0 18px}.shops .card.shop{justify-content:space-between}.page .card a.btn-rk{display:block;margin-top:auto;text-align:center;background:#BF0000;color:#fff!important;text-decoration:none!important;font-size:16px!important;font-weight:700;border-radius:999px;padding:12px 16px}.page .card a.btn-rk:hover{background:#8C0000}.page .card a.btn-amz{display:block;margin-top:8px;text-align:center;background:#FFD814;color:#13262E!important;text-decoration:none!important;font-size:16px!important;font-weight:700;border-radius:999px;padding:12px 16px;border:1px solid #F2C200}.page .card a.btn-amz:hover{background:#F7CA00}\n' + '.shops{grid-template-columns:repeat(auto-fill,minmax(260px,1fr))!important}.shops .card.shop{flex-direction:column;gap:10px;padding:16px}.shop-pic{display:block;background:#fff;border-radius:8px;overflow:hidden;border:1px solid #EFE8D8}.shop-pic img{width:100%;height:240px;object-fit:contain;display:block}.shop-body{flex:1;min-width:0;display:flex;flex-direction:column;gap:6px}.page .shop-body h3 a{color:#13262E!important;text-decoration:none!important}.page .shop-body p{font-size:15px!important;margin:0}.shop-btns{display:flex;gap:8px;margin-top:auto;padding-top:6px}.page .shop-btns a.btn-rk,.page .shop-btns a.btn-amz{flex:1;margin:0;padding:10px 8px;font-size:15px!important}.page a.plink{color:#BF0000;font-weight:700;text-decoration:underline}@media(max-width:600px){.shop-pic img{height:260px}}\n' + '.pick{display:flex;gap:14px;align-items:center;background:#FFF8E6;border:2px solid #E0B44C;border-radius:12px;padding:14px;margin:0 0 26px}.pick-pic{flex:0 0 120px;background:#fff;border-radius:8px;overflow:hidden;border:1px solid #EFE8D8}.pick-pic img{width:120px;height:120px;object-fit:contain;display:block}.pick-body{flex:1;min-width:0;display:flex;flex-direction:column;gap:4px}.page p.pick-h{display:inline-block;align-self:flex-start;background:#E0B44C;color:#13262E;font-weight:700;font-size:14px!important;border-radius:999px;padding:2px 12px;margin:0}.page p.pick-n{font-size:18px!important;font-weight:700;margin:0;line-height:1.5}.page .pick-n a{color:#13262E!important;text-decoration:none!important}.page p.pick-s{font-size:14px!important;color:#55666C;margin:0}.page .pick .shop-btns a.btn-rk,.page .pick .shop-btns a.btn-amz{flex:1;display:block;text-align:center;text-decoration:none!important;font-weight:700;border-radius:999px;padding:10px 8px;font-size:15px!important}.page .pick a.btn-rk{background:#BF0000;color:#fff!important}.page .pick a.btn-amz{background:#FFD814;color:#13262E!important;border:1px solid #F2C200}@media(max-width:600px){.pick{flex-direction:column;align-items:stretch}.pick-pic{flex:none;align-self:center}.pick-pic img{width:160px;height:160px}}\n'
CHECK = '<svg width="22" height="22" viewBox="0 0 22 22" aria-hidden="true"><circle cx="11" cy="11" r="10" fill="#0E5E78"/><path d="M6.5 11.5l3 3 6-6.5" stroke="#fff" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'

# カテゴリのアイコン（文字ラベルなし）
ICON = {
 'interdental': '<svg width="56" height="56" viewBox="0 0 56 56" aria-hidden="true"><rect width="56" height="56" rx="12" fill="#E3EEF0"/><rect x="10" y="26" width="26" height="4" rx="2" fill="#0E5E78"/><g stroke="#1C7F78" stroke-width="2" stroke-linecap="round"><path d="M36 22v12M39 21v14M42 22v12M45 23v10"/></g></svg>',
 'brush': '<svg width="56" height="56" viewBox="0 0 56 56" aria-hidden="true"><rect width="56" height="56" rx="12" fill="#F3E6D3"/><rect x="8" y="30" width="32" height="6" rx="3" fill="#C9894B"/><rect x="34" y="20" width="14" height="10" rx="2" fill="#FFFFFF" stroke="#C9894B" stroke-width="2"/><g stroke="#C9894B" stroke-width="1.6"><path d="M37 22v6M41 22v6M45 22v6"/></g></svg>',
 'paste': '<svg width="56" height="56" viewBox="0 0 56 56" aria-hidden="true"><rect width="56" height="56" rx="12" fill="#E6EEE2"/><path d="M14 22h22l6 6-6 6H14z" fill="#FFFFFF" stroke="#4F7F4A" stroke-width="2"/><rect x="42" y="25" width="5" height="6" rx="1" fill="#4F7F4A"/><path d="M20 28h10" stroke="#4F7F4A" stroke-width="2" stroke-linecap="round"/></svg>',
 'cancer': '<svg width="56" height="56" viewBox="0 0 56 56" aria-hidden="true"><rect width="56" height="56" rx="12" fill="#E3ECF2"/><path d="M28 40s-12-7-12-15a6 6 0 0 1 12-2 6 6 0 0 1 12 2c0 8-12 15-12 15z" fill="#FFFFFF" stroke="#0E5E78" stroke-width="2.2"/></svg>',
 'pet': '<svg width="56" height="56" viewBox="0 0 56 56" aria-hidden="true"><rect width="56" height="56" rx="12" fill="#F2ECE3"/><ellipse cx="28" cy="34" rx="8" ry="6" fill="#8A6A4A"/><circle cx="18" cy="25" r="3.2" fill="#8A6A4A"/><circle cx="24" cy="19" r="3.2" fill="#8A6A4A"/><circle cx="32" cy="19" r="3.2" fill="#8A6A4A"/><circle cx="38" cy="25" r="3.2" fill="#8A6A4A"/></svg>',
 'tongue': '<svg width="56" height="56" viewBox="0 0 56 56" aria-hidden="true"><rect width="56" height="56" rx="12" fill="#F2E3E3"/><path d="M14 22c4 10 24 10 28 0" stroke="#A65A5A" stroke-width="2.4" fill="none" stroke-linecap="round"/><ellipse cx="28" cy="31" rx="9" ry="7" fill="#E7A7A7"/><path d="M28 26v8" stroke="#C98585" stroke-width="1.6" stroke-linecap="round"/></svg>',
}
WRITER = '<img src="/avatar.webp" width="96" height="96" alt="歯周病専門医のイラスト" style="width:96px;height:96px;border-radius:50%;object-fit:cover;object-position:center 20%;flex:0 0 96px">'

def head(title, desc, path, extra_ld=None, og=None, ogtype='website'):
    full = title if title == SITE + '｜歯周病専門医が選ぶセルフケア用品と使い方' else f'{title}｜{SITE}'
    ld = extra_ld or {"@context":"https://schema.org","@type":"WebSite","name":SITE,"url":URL+'/',
          "publisher":{"@type":"Organization","name":"株式会社Sand Bank","alternateName":"Sand Bank Inc.","url":URL+'/'}}
    return f'''<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-MRCGDT6B"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());</script>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{URL}{path}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta property="og:type" content="{ogtype}">
<meta property="og:site_name" content="{SITE}">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{URL}{path}">
<meta property="og:image" content="{og or URL+'/ogp.jpg'}">
<meta property="og:locale" content="ja_JP">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0E5E78">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@700&amp;family=Noto+Sans+JP:wght@400;500;700&amp;display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<header class="site"><div class="wrap">
<a class="logo" href="/"><b>{SITE}</b><small>by 歯周病専門医</small></a>
<nav class="main" aria-label="メインメニュー">
<a href="/best/">おすすめ</a><a href="/#topics">テーマ</a><a href="/#articles">記事</a><a href="/#writer">書いている人</a><a href="/about/">運営者情報</a>
</nav>
</div></header>
'''

FOOT = f'''<footer class="site"><div class="wrap">
<nav aria-label="フッターメニュー">
<a href="/best/">おすすめ</a><a href="/about/">運営者情報</a><a href="/contact/">お問い合わせ</a><a href="/ad-policy/">広告について</a><a href="/privacy/">プライバシーポリシー</a><a href="/disclaimer/">免責事項</a>
</nav>
<p>当サイトの記事には、商品を紹介する広告（アフィリエイト）が含まれることがあります。</p>
<p>© 2026 {SITE}（運営：株式会社Sand Bank）</p>
</div></footer>
</body>
</html>
'''


import re as _re2
def _align_tables(html):
    """表のセルは中央寄せ。ただし長い文章が入る列だけは左寄せ（列ごとにそろえる）"""
    def fix(m):
        t = m.group(0)
        rows = _re2.findall(r'<tr>(.*?)</tr>', t, _re2.S)
        longcols = set()
        for r in rows:
            cells = _re2.findall(r'<(t[hd])\b[^>]*>(.*?)</t[hd]>', r, _re2.S)
            for i,(tag,c) in enumerate(cells):
                if tag=='td' and len(_re2.sub(r'<[^>]+>','',c).replace('<br>','')) > 24: longcols.add(i)
        if not longcols: return t
        def fixrow(rm):
            r = rm.group(1); i = -1
            def fc(cm):
                nonlocal i; i += 1
                if cm.group(1)=='td' and i in longcols and 'class=' not in cm.group(2):
                    return f'<td class="tl"{cm.group(2)}>'
                return cm.group(0)
            return '<tr>' + _re2.sub(r'<(t[hd])\b([^>]*)>', fc, r) + '</tr>'
        return _re2.sub(r'<tr>(.*?)</tr>', fixrow, t, flags=_re2.S)
    return _re2.sub(r'<table class="info[^"]*".*?</table>', fix, html, flags=_re2.S)

def write(path, html):
    d = os.path.join(OUT, path.strip('/'))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, 'index.html'), 'w') as f:
        f.write(_align_tables(html))

def page(path, title, desc, body, ld=None):
    write(path, head(title, desc, path, ld) + f'<main class="narrow page">\n<h1>{title}</h1>\n{body}\n<p class="note">最終更新：{UPDATED}</p>\n</main>\n' + FOOT)

# ---------------- トップ ----------------
topics = [
 ('interdental','歯間ブラシ・フロス','歯と歯のすき間は、歯ブラシだけでは届きにくい場所です。サイズの選び方から始めます。'),
 ('brush','歯ブラシ・電動歯ブラシ','毛のかたさ、ヘッドの大きさ、電動にするかどうか。迷いやすい点を整理します。'),
 ('paste','歯みがき粉・洗口液','成分表示のどこを見ればいいか。目的に合わせた選び方を紹介します。'),
 ('tongue','舌・入れ歯・マウスピース','歯以外のお手入れも、毎日の気持ちよさにつながります。道具と順番をまとめます。'),
 ('cancer','がん治療と口のケア','頭や首のがん治療を受けた歯周病専門医が、治療前・中・後の口と体のケアを書いています。'),
 ('pet','ペットの歯のケア','犬と猫の歯みがき、歯石取り、デンタルガム。愛犬ペリオとの経験をもとにまとめます。'),
]
TOPIC_URL={'interdental':'/category/interdental/','brush':'/category/toothbrush/','paste':'/category/toothpaste/','tongue':'/category/tongue-denture/','cancer':'/category/cancer/','pet':'/category/pet/'}
articles = [
 ('歯間ブラシの選び方（サイズ・形・素材）', A1.SLUG),
 ('フロスと歯間ブラシ、どっちを使う？', A2.SLUG),
 ('電動歯ブラシは必要？ 選ぶなら音波式', A3.SLUG),
 ('歯ぐきが気になる人の歯みがき粉の選び方', A4.SLUG),
 ('舌ブラシは使うべき？ 毎日の使い方', A5.SLUG),
 ('ウォーターフロス（口腔洗浄器）は必要？', A6.SLUG),
 ('知覚過敏の歯みがき粉の選び方', A7.SLUG),
 ('マウスウォッシュ（洗口液）の選び方', A8.SLUG),
 ('ホワイトニング歯みがき粉は効く？', A9.SLUG),
 ('インプラントのお手入れ道具', A10.SLUG),
 ('ワンタフトブラシの使いどころ', A11.SLUG),
 ('入れ歯・マウスピースのお手入れ', A12.SLUG),
 ('歯ブラシの選び方（かたさ・毛の長さ）', A13.SLUG),
 ('子どもの仕上げみがきは何歳まで？', A14.SLUG),
 ('寝る前のセルフケアの順番', A15.SLUG),
 ('歯ぎしり用マウスピースは市販でいい？', A16.SLUG),
 ('口臭の原因とセルフチェック', A17.SLUG),
 ('歯ぐきから血が出るときは？', A18.SLUG),
 ('矯正中のお手入れ道具', A19.SLUG),
 ('妊娠中の歯ぐきケア', A20.SLUG),
 ('糖尿病と歯周病の関係', A21.SLUG),
 ('高齢の親の口のケア', A22.SLUG),
 ('大人にもフッ素は必要？', A23.SLUG),
 ('食後すぐの歯みがきはダメ？', A24.SLUG),
 ('歯ブラシの交換時期', A25.SLUG),
 ('ソニッケアーとオーラルB、どっち？', A26.SLUG),
 ('歯ぐきが下がるのは年のせい？', A27.SLUG),
 ('歯石は自分で取れる？', A28.SLUG),
 ('歯周病の初期症状セルフチェック', A29.SLUG),
 ('たばこと歯周病', A30.SLUG),
 ('歯周病は治る？ 治療の流れ', A31.SLUG),
 ('口が乾く（ドライマウス）', A32.SLUG),
 ('子どものフッ素の使い方', A33.SLUG),
 ('日中の食いしばり', A34.SLUG),
 ('旅行・出張のオーラルケア', A35.SLUG),
 ('インプラントは何年もつ？', A36.SLUG),
 ('インプラント周囲炎のサイン', A37.SLUG),
 ('フロスの選び方', A38.SLUG),
 ('キシリトールガムは効く？', A39.SLUG),
 ('口内炎のセルフケア', A40.SLUG),
 ('替えブラシ、互換品でもいい？', A41.SLUG),
 ('入れ歯安定剤は使っていい？', A42.SLUG),
 ('子どもの歯ブラシの選び方', A43.SLUG),
 ('歯ぐきマッサージは効く？', A44.SLUG),
 ('コーヒー・ワインの着色を防ぐには', A45.SLUG),
 ('乳酸菌サプリは歯周病に効く？', A46.SLUG),
 ('安い電動歯ブラシでも大丈夫？', A47.SLUG),
 ('子ども用の電動歯ブラシ', A48.SLUG),
 ('寝るときの口閉じテープは効く？', A49.SLUG),
 ('市販のホワイトニングキットは効く？', A50.SLUG),
 ('放射線治療の前に歯科でしておくこと', A51.SLUG),
 ('放射線治療のあと口が乾くとき', A52.SLUG),
 ('唾液が減った口のむし歯予防', A53.SLUG),
 ('味がしない。味覚はいつ戻る？', A54.SLUG),
 ('のどが痛い・飲みこみにくい時期の食事', A55.SLUG),
 ('がん治療中に体重を落とさない栄養', A56.SLUG),
 ('抗がん剤治療中のスキンケア', A57.SLUG),
 ('がん治療中・治療後に眠れないとき', A58.SLUG),
 ('首の手術のあとの首・肩のこわばり', A59.SLUG),
 ('首の手術のあと声がかすれる・出にくい', A60.SLUG),
 ('がん治療のあと、体力を戻す運動', A61.SLUG),
 ('首の手術・がん治療で入院するときの持ち物', A62.SLUG),
 ('首の手術のあとの傷あとケア', A63.SLUG),
 ('放射線治療中の口内炎', A64.SLUG),
 ('放射線治療のあとの歯の治療と顎骨壊死', A65.SLUG),
 ('首の手術・放射線のあとの開口障害', A66.SLUG),
 ('放射線治療で増える痰', A67.SLUG),
 ('抗がん剤で髪が抜けたら', A68.SLUG),
 ('放射線治療のあとの口臭', A69.SLUG),
 ('がん治療中の便秘', A70.SLUG),
 ('がん治療の疲れやすさ', A71.SLUG),
 ('ブロッコリースプラウトとスルフォラファン', A72.SLUG),
 ('抗がん剤の吐き気', A73.SLUG),
 ('抗がん剤のしびれと手の冷却', A74.SLUG),
 ('首の手術のあとの感覚とひげそり', A75.SLUG),
 ('がん治療のあとの仕事復帰', A76.SLUG),
 ('放射線治療のあとの歯科の定期検診', A77.SLUG),
 ('放射線治療のあとの喉のイガイガと咳', A78.SLUG),
 ('犬の歯石取りの費用', A79.SLUG),
 ('犬の歯みがきジェル比較', A80.SLUG),
 ('犬のデンタルガム・かむおもちゃ', A81.SLUG),
 ('犬の口臭チェック', A82.SLUG),
    ('歯みがきを嫌がる犬の慣らし方', A83.SLUG),
    ('子犬の乳歯が抜けない（乳歯遺残）', A84.SLUG),
    ('猫の歯みがき、どうする？', A85.SLUG),
    ('がん治療で落ちた体力と筋肉を戻す', A86.SLUG),
    ('食後の血糖値をリブレ2で測ってみた', A87.SLUG),
    ('オーラリング・Apple Watch・体組成計で何が分かる？', A88.SLUG),
    ('血圧は毎日測るべき？', A89.SLUG),
    ('サウナでミトコンドリアは元気になる？', A90.SLUG),
    ('深部体温は上げられる？', A91.SLUG),
    ('血糖値を上げにくい日本食の食べ方', A92.SLUG),
    ('犬の歯石取りのあと、きれいな歯を保つには', A93.SLUG),
    ('睡眠負債は返すのが大変', A94.SLUG),
    ('歯ぎしりは「眠りの浅さ」のサイン？', A95.SLUG),
    ('猫の口がくさい？', A96.SLUG),
    ('がん治療と口のケア まとめ', A97.SLUG),
    ('犬と猫の歯のケア まとめ', A98.SLUG),
    ('歯周病専門医がすすめるセルフケア用品', A99.SLUG),
    ('歯周病を防ぐ毎日のセルフケア 完全ガイド', A100.SLUG),
    ('歯の根元のむし歯を防ぐには', A101.SLUG),
    ('シスプラチン・カルボプラチンで手足がしびれる？', A102.SLUG),
    ('シスプラチンで耳鳴りがする・聞こえにくい', A103.SLUG),
    ('アービタックスで皮膚が乾燥する・ぶつぶつが出る', A104.SLUG),
    ('抗がん剤で髪が抜けたときの帽子・ストール選び', A105.SLUG),
    ('カーテンのすき間から光が漏れて眠れない', A106.SLUG),
    ('前開きのリカバリーウェアの選び方', A107.SLUG),
    ('半夏瀉心湯は口内炎に効く？', A108.SLUG),
    ('味覚障害に亜鉛サプリは効く？', A109.SLUG),
    ('とろみ剤はどれがいい？', A110.SLUG),
    ('夜中に口が乾いて目がさめる', A111.SLUG),
]
articles = [a for a in articles if not isinstance(a,tuple) or a[1] in PUB]
top = head(SITE + '｜歯周病専門医が選ぶセルフケア用品と使い方',
  '歯ブラシ・歯間ブラシ・フロス・歯みがき粉。毎日のセルフケアの道具の選び方と使い方を、歯周病専門医がやさしく解説します。', '/')
top += f'''<main>
<section class="hero"><div class="wrap">
<div class="txt">
<p class="eyebrow">DENTAL CARE GUIDE</p>
<h1><span style="display:inline-block">毎日の歯みがきを、</span><span style="display:inline-block">歯周病専門医の目線で</span><span style="display:inline-block">選びなおす。</span></h1>
<p class="lead">歯ブラシ、歯間ブラシ、フロス、歯みがき粉。お店にたくさん並ぶ道具の選び方と使い方を、歯周病専門医がやさしく解説します。</p>
<div class="box"><ul>
<li>{CHECK}<span>自分に合う道具の選び方がわかります</span></li>
<li>{CHECK}<span>正しい使い方と、続けるコツがわかります</span></li>
<li>{CHECK}<span>歯医者さんに相談したほうがいいサインがわかります</span></li>
</ul></div>
</div>
<figure><img src="/dental-hero.jpg" width="900" height="1125" fetchpriority="high" alt="明るい洗面所の白い棚に、歯ブラシや歯間ブラシ、フロスなどが並んだ写真"></figure>
</div></section>

<section class="block alt" id="topics"><div class="wrap">
<p class="eyebrow">TOPICS</p>
<h2 class="sec">どんなことが書いてありますか？</h2>
<p class="sec-lead">お口のセルフケアを、4つのテーマに分けて紹介します。まずは気になるところから読んでみてください。</p>
<div class="cards">
''' + ''.join(f'<article class="card">{ICON[k]}<h3><a href="{TOPIC_URL[k]}">{t}</a></h3><p>{d}</p></article>\n' for k,t,d in topics) + '''</div>
</div></section>

<section class="block" id="articles"><div class="wrap">
<p class="eyebrow">ARTICLES</p>
<h2 class="sec">記事</h2>
<p class="sec-lead">歯周病専門医が、診療室でお話ししている選び方をまとめています。気になる記事から読んでみてください。</p>
<ul class="list">
''' + ''.join((f'<li><a class="t" href="{a[1]}">{a[0]}</a><span class="badge new">公開中</span></li>\n' if isinstance(a,tuple) else f'<li><span class="t">{a}</span><span class="badge">準備中</span></li>\n') for a in articles) + f'''</ul>
</div></section>

<section class="block alt" id="writer"><div class="wrap">
<p class="eyebrow">WRITER</p>
<h2 class="sec">だれが書いていますか？</h2>
<div class="writer">{WRITER}
<div class="w">
<h3>歯周病専門医</h3>
<p>日本歯周病学会の歯周病専門医です。毎日、診療室で患者さんの歯ぐきを見ています。</p>
<p>「どの歯ブラシがいいですか？」とよく聞かれます。診療室でお話ししている選び方を、ここにまとめていきます。</p>
<p>自身も咽頭がんの治療で、食べられないつらさを経験しました。口の病気で食事に困る人を減らしたいと思い、書いています。</p>
<div style="display:flex;align-items:center;gap:14px;margin-top:14px"><img src="/perio-avatar.webp" width="72" height="72" alt="チワワのペリオのイラスト" style="width:72px;height:72px;border-radius:50%;flex:0 0 72px"><p style="margin:0"><b>ペリオ</b>（チワワ・6歳）もいっしょに暮らしています。犬の歯のケアは、ペリオで試したことを書いています。</p></div>
<p><a href="/writer/">プロフィールをくわしく見る</a></p>
<p class="note">記事は一般的な情報です。歯ぐきの出血や痛みがあるときは、かかりつけの歯科医院に相談してください。</p>
</div></div>
</div></section>

<section class="block"><div class="narrow">
<div class="box" style="border-color:#C9894B">
<h3 style="font-size:18px;margin-bottom:8px">広告についてのお知らせ</h3>
<p style="font-size:15px">記事の中で、商品を紹介するリンク（広告）を使うことがあります。紹介する商品は、歯科医の目で選んでいます。広告を出す会社から、紹介の内容を指示されることはありません。</p>
<p style="font-size:15px;margin-top:8px"><a href="/ad-policy/">広告についてくわしく見る</a></p>
</div>
</div></section>
</main>
''' + FOOT
write('/', top)

# ---------------- 書いている人 ----------------
WRITER_ADD = open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'writer_add.html'),encoding='utf-8').read().replace('@@ROWS@@', ''.join(f'<tr><th scope="row"><a href="/category/{v}/">{c}</a></th><td>{sum(1 for a in [A1]+MORE if getattr(a,"CAT","歯間ブラシ・フロス")==c)}本</td></tr>' for c,v in {'歯間ブラシ・フロス':'interdental','歯ブラシ・電動歯ブラシ':'toothbrush','歯みがき粉・洗口液':'toothpaste','舌・入れ歯・マウスピース':'tongue-denture','がん治療と口のケア':'cancer','ペットの歯のケア':'pet'}.items()))
WRITER_LD = {"@context":"https://schema.org","@type":"ProfilePage","url":URL+"/writer/","mainEntity":{"@type":"Person","name":"歯周病専門医","jobTitle":"日本歯周病学会 歯周病専門医","url":URL+"/writer/",
 "hasCredential":{"@type":"EducationalOccupationalCredential","credentialCategory":"専門医","name":"日本歯周病学会 歯周病専門医"},
 "memberOf":[{"@type":"Organization","name":"日本歯周病学会"},{"@type":"Organization","name":"American Academy of Periodontology"}],
 "knowsAbout":["歯周病","歯周病治療","インプラント周囲のケア","セルフケア用品","頭頸部がん治療中の口腔ケア","犬の歯のケア"]}}
page('/writer/', '書いている人', 'デンタルケア図鑑を書いている歯周病専門医のプロフィールです。咽頭がんの治療で食べられない時期を経験し、口の病気で食事に困る人のために情報を発信しています。', '''
<div class="box" style="margin-bottom:24px"><p>日本歯周病学会の歯周病専門医です。咽頭がんの治療で、食事がとれないつらさを経験しました。口の病気で食べられない人を減らしたいと思い、この図鑑を書いています。</p></div>
<h2>どんな歯科医師ですか？</h2>
<p>毎日、診療室で歯周病やインプラントの治療をしています。</p>
<table class="info"><colgroup><col style="width:32%"><col style="width:68%"></colgroup><tbody>
<tr><th scope="row">専門</th><td>日本歯周病学会 歯周病専門医</td></tr>
<tr><th scope="row">所属</th><td>米国歯周病学会（AAP）会員</td></tr>
<tr><th scope="row">学んだ場所</th><td>アメリカ（歯周病）、スペイン（インプラント）</td></tr>
</tbody></table>
<p>アメリカとヨーロッパ、両方の考え方を学んだことが、今の治療の土台になっています。</p>
<h2>なぜ、この図鑑を書いているのですか？</h2>
<p>きっかけは、自分自身のがんの治療でした。</p>
<table class="info"><colgroup><col style="width:32%"><col style="width:68%"></colgroup><tbody>
<tr><th scope="row">診断</th><td>咽頭がん（ステージ4）と診断されました</td></tr>
<tr><th scope="row">治療</th><td>パクリタキセルなどの抗がん剤治療、頸部郭清術、35回の放射線治療を受けました</td></tr>
<tr><th scope="row">治療中</th><td>食事がまともにとれず、体重が20kg落ちました</td></tr>
<tr><th scope="row">回復後</th><td>口の病気で食べられない人のために、活動を始めました</td></tr>
</tbody></table>
<p>食べられない毎日は、体だけでなく、気持ちも弱らせます。回復したとき、同じように困る人の力になりたいと考えました。</p>
<h2>いっしょに暮らす犬は？</h2>
<div style="display:flex;align-items:center;gap:16px;border:1px solid #E4DBC8;border-radius:12px;padding:14px 16px;background:#fff"><img src="/perio-avatar.webp" width="96" height="96" alt="チワワのペリオのイラスト" style="width:96px;height:96px;border-radius:50%;flex:0 0 96px"><div><h3 style="font-size:18px;margin:0 0 6px">ペリオ（チワワ・6歳）</h3><p style="margin:0">歯周病専門医の家の犬ですが、6歳で歯石取りを受けました。それからは、毎日のホームケアを習慣にしています。</p></div></div>
<p>犬の歯のケアの記事では、ペリオで実際に試したことや、かかった費用をそのまま書いています。</p>
<p><a href="/dog-dental-cleaning-cost/">ペリオの歯石取りの記事を読む</a></p>
<h2>どんな活動をしていますか？</h2>
<div class="cards">
<article class="card"><h3>情報発信</h3><p>この図鑑で、毎日のセルフケアと、受診の目安をわかりやすく伝えています。</p></article>
<article class="card"><h3>食べられない時期を減らす</h3><p>自分の医院では、治療中に食べられない時期をなるべく減らすしくみをつくっています。</p></article>
</div>
''' + WRITER_ADD + '''<p>記事は一般的な情報で、診断や治療の代わりにはなりません。気になる症状があるときは、かかりつけの歯科医院や主治医に相談してください。</p>
''', WRITER_LD)

# ---------------- 運営者情報 ----------------
# ---------------- おすすめ（固定ページ） ----------------
import best_pages as BP
for _p,_t,_d,_b in BP.PAGES:
    page(_p,f'{_t}【{BP.MONTH}】',_d,'<nav class="note" aria-label="パンくずリスト"><a href="/">デンタルケア図鑑</a> ＞ <a href="/best/">おすすめ</a></nav>\n'+_b)
page('/best/','歯周病専門医が選ぶ おすすめのケア用品','歯周病専門医が選ぶ、電動歯ブラシ・歯間ブラシとフロス・歯みがき粉のおすすめをまとめたページです。', '<div class="box" style="margin-bottom:24px"><p>毎日のケアに使う道具を、歯周病専門医が目的別に選びました。どれも、自分で使っているもの、患者さんにすすめているものです。</p></div>\n<div class="rels">'+''.join(f'<a class="rel" href="{_p}"><span>{_t}</span></a>' for _p,_t,_d,_b in BP.PAGES)+'</div>\n<p>商品の選び方の考え方は、<a href="/writer/">書いている人</a>のページで紹介しています。</p>')

page('/contact/','お問い合わせ','デンタルケア図鑑へのお問い合わせ方法です。記事の内容の誤り、商品掲載のご相談などは、お問い合わせフォームからご連絡ください。', '''
<div class="box" style="margin-bottom:24px"><p>デンタルケア図鑑へのお問い合わせは、<b>お問い合わせフォーム</b>で受け付けています。</p><p style="text-align:center;margin:16px 0 4px"><a href="https://docs.google.com/forms/d/e/1FAIpQLSc6eh-m5t8rSlKHuYohBIV-lpvsyEGumwOYktXSlkD3LMcd_Q/viewform" target="_blank" rel="noopener" style="display:inline-block;background:#0E5E78;color:#fff!important;font-weight:700;font-size:18px!important;padding:14px 28px;border-radius:999px;text-decoration:none">お問い合わせフォームを開く</a></p><p class="note" style="text-align:center;margin:6px 0 0">Googleフォームが別の画面で開きます</p></div>
<h2>運営者</h2>
<table class="info"><colgroup><col style="width:32%"><col style="width:68%"></colgroup><tbody>
<tr><th scope="row">運営会社</th><td>株式会社Sand Bank</td></tr>
</tbody></table>
<h2>どんなお問い合わせを受け付けていますか？</h2>
<div class="cards">
<article class="card"><h3>記事の誤り</h3><p>内容のまちがいや、古くなった情報のご指摘。確認して記事を直します。</p></article>
<article class="card"><h3>掲載のご相談</h3><p>商品の掲載や取材のご相談。内容によってはお受けできないことがあります。</p></article>
</div>
<h2>お返事について</h2>
<p>お返事には、数日いただくことがあります。すべてのお問い合わせにお返事できない場合もあります。</p>
<p><b>個別の症状や治療のご相談には、お答えできません。</b>口の中を見ないと、正しい判断ができないためです。気になる症状があるときは、かかりつけの歯科医院に相談してください。</p>
''')

page('/about/', '運営者情報', 'デンタルケア図鑑の運営者情報です。運営は株式会社Sand Bankです。', f'''
<div class="box" style="margin-bottom:24px"><p>「デンタルケア図鑑」は、株式会社Sand Bankが運営しています。記事は、歯周病専門医が書いています。</p></div>
<table class="info"><tbody>
<tr><th scope="row">サイト名</th><td>{SITE}</td></tr>
<tr><th scope="row">URL</th><td>{URL}/</td></tr>
<tr><th scope="row">運営会社</th><td>株式会社Sand Bank（サンドバンク）</td></tr>
<tr><th scope="row">設立</th><td>2021年</td></tr>
<tr><th scope="row">所在地</th><td>〒206-0013<br>東京都多摩市<span style="white-space:nowrap">桜ヶ丘1-60-33</span></td></tr>
<tr><th scope="row">事業内容</th><td>Webメディアの運営</td></tr>
<tr><th scope="row">記事の執筆</th><td>歯周病専門医</td></tr>
<tr><th scope="row">お問い合わせ</th><td><a href="/contact/">お問い合わせフォーム</a></td></tr>
</tbody></table>
<h2>お問い合わせについて</h2>
<p>記事の内容へのご意見や、誤りのご指摘は、上のメールアドレスにお送りください。</p>
<p>個別のお口の状態についてのご相談には、お答えできません。お口の中を見ないと、正しい判断ができないためです。気になることがあれば、お近くの歯科医院に相談してください。</p>
''')

# ---------------- 広告について ----------------
page('/ad-policy/', '広告について', 'デンタルケア図鑑の広告（アフィリエイト）についての方針です。', '''
<div class="box" style="margin-bottom:24px"><ul>
<li>''' + CHECK + '''<span>記事には、商品を紹介する広告リンクが含まれることがあります</span></li>
<li>''' + CHECK + '''<span>広告を含む記事には、冒頭に「PR」とはっきり書きます</span></li>
<li>''' + CHECK + '''<span>紹介する商品は、歯科医の目で選んでいます</span></li>
</ul></div>
<h2>広告のしくみ</h2>
<p>当サイトは、アフィリエイトプログラムに参加しています。記事のリンクから商品が購入されると、運営会社に紹介料が支払われます。</p>
<p>購入する方の支払い金額が、このしくみで高くなることはありません。</p>
<p>参加しているプログラムの例：A8.net、もしもアフィリエイト、Amazonアソシエイト、楽天アフィリエイト など</p>
<p>Amazonのアソシエイトとして、当サイトは適格販売により収入を得ています。</p>
<h2>商品を選ぶときの基準</h2>
<ol>
<li>歯科医院で患者さんに説明するときと、同じ考え方で選びます</li>
<li>紹介料の高さでは選びません</li>
<li>効果を言い切る書き方はしません。「〜が期待できる」までにとどめます</li>
<li>価格や仕様は、メーカーや販売店の公式情報で確認した日を書きます</li>
</ol>
<h2>法律やルールについて</h2>
<p>景品表示法（ステルスマーケティングの規制）にしたがって、広告であることがわかるように表示しています。お口の健康についての記事では、医療広告ガイドラインの考え方も守ります。</p>
''')

# ---------------- プライバシーポリシー ----------------
page('/privacy/', 'プライバシーポリシー', 'デンタルケア図鑑（運営：株式会社Sand Bank）のプライバシーポリシーです。', '''
<p>株式会社Sand Bank（以下「当社」）は、当社が運営する「デンタルケア図鑑」（以下「当サイト」）で取り扱う個人情報を、次のとおり大切に扱います。</p>
<h2>1. 集める情報</h2>
<p>お問い合わせのメールをいただいたときに、お名前・メールアドレス・お問い合わせ内容をお預かりします。</p>
<h2>2. 使う目的</h2>
<ul><li>お問い合わせへの返信のため</li><li>記事の誤りを直すなど、当サイトをよりよくするため</li></ul>
<h2>3. 第三者への提供</h2>
<p>法令にもとづく場合をのぞき、ご本人の同意なく第三者に提供しません。</p>
<h2>4. Cookie（クッキー）と広告</h2>
<p>当サイトは、アフィリエイトプログラムを利用しています。広告のリンクを通じて商品が購入されたことを確かめるため、広告を配信する会社がCookieを使うことがあります。</p>
<p>Cookieには、お名前やメールアドレスなど、個人を特定する情報は含まれません。ブラウザの設定で、Cookieを無効にすることもできます。</p>
<h2>5. アクセス解析</h2>
<p>当サイトでは、Googleが提供するアクセス解析ツール「Googleアナリティクス」を使っています。どのページがどれだけ読まれているかを知り、記事をよりよくするためです。</p>\n<p>Googleアナリティクスは、Cookieを使ってアクセスの情報を集めます。この情報に、お名前など個人を特定する情報は含まれません。データの扱いは、<a href="https://policies.google.com/technologies/partner-sites?hl=ja" target="_blank" rel="noopener">Googleのポリシーと規約</a>をごらんください。</p>\n<p>ブラウザの設定でCookieを無効にすると、情報の収集を止められます。</p>
<h2>6. 開示・訂正・削除</h2>
<p>ご本人から、お預かりした個人情報の開示・訂正・削除のご依頼があったときは、ご本人であることを確認したうえで対応します。</p>
<h2>7. このページの変更</h2>
<p>内容は、必要に応じて変更することがあります。変更後の内容は、このページに載せた時点から有効になります。</p>
<h2>8. お問い合わせ先</h2>
<p>株式会社Sand Bank<br>お問い合わせ：<a href="/contact/">お問い合わせフォーム</a></p>
''')

# ---------------- 免責事項 ----------------
page('/disclaimer/', '免責事項', 'デンタルケア図鑑の免責事項です。', '''
<div class="box" style="margin-bottom:24px"><p>当サイトの記事は、セルフケアについての一般的な情報です。診断や治療のかわりにはなりません。</p></div>
<h2>お口の状態についての判断</h2>
<p>歯ぐきの出血・腫れ・痛み・しみるなどの症状があるときは、自己判断をせずに歯科医院を受診してください。</p>
<h2>情報の正確さ</h2>
<p>できるかぎり正確な情報を載せるよう努めています。ただし、商品の価格や仕様は変わることがあります。購入の前に、メーカーや販売店の最新情報を確認してください。</p>
<h2>損害について</h2>
<p>当サイトの情報を利用したことで生じた損害について、当社は責任を負いかねます。</p>
<h2>リンク先について</h2>
<p>当サイトからリンクしている外部のサイトの内容について、当社は責任を負いかねます。</p>
''')


ALL_ART = [A1] + MORE
CLUSTERS = [[74,102],[68,105],[57,104],[61,86,88],[58,94,106,95,107],[64,108,40],[54,109],[55,110,56,73],[52,111,32,53],
 [59,60,63,75,66,62],[51,53,65,77],[67,78],[69,17,5],[103,102],[87,92,89],[90,91],[71,76,70],[79,80,81,82,83,84,93],[85,96],
 [16,95,34],[3,26,47,41,48],[1,2,38,6],[14,43,48,33],[9,50,45],[29,31,18,21,30,27,46,44,28],[10,36,37],[12,42,22],[4,7,8,23],
 [72,56],[11,19,35],[13,25,24,15],[20,21],[39,23],[44,27,18],[28,29],[90,91,86],[20,14],[101,27,7,23]]
CSS += '.bestbn{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;margin:0 0 28px}.bestbn a{position:relative;display:flex;flex-direction:column;justify-content:center;gap:4px;min-height:120px;border-radius:12px;overflow:hidden;padding:18px 20px;text-decoration:none!important;color:#fff!important}.bestbn a .bg{position:absolute;inset:-12px;background-size:cover;background-position:center;filter:blur(3px);transform:scale(1.05)}.bestbn a::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(14,94,120,.82) 0%,rgba(14,94,120,.55) 60%,rgba(14,94,120,.25) 100%)}.bestbn a>span:not(.bg){position:relative;z-index:1}.bestbn .k{font-size:14px!important;font-weight:700;opacity:.9}.bestbn .t{font-size:18px!important;font-weight:700;line-height:1.5}.bestbn .m{font-size:15px!important}.bestbn a>span:not(.bg){text-shadow:0 1px 3px rgba(0,0,0,.35)}.bestbn a:hover::after{opacity:.9}\n'
CSS += '.page p.bestln{display:flex;flex-direction:column;align-items:center;gap:2px;text-align:center;background:#E3EEF0;border-radius:10px;padding:12px 16px;margin:0 0 26px}.page .bestln .mc{font-size:14px!important;font-weight:700;color:#0E5E78}.page .bestln a{font-size:17px!important;font-weight:700;color:#0E5E78;text-decoration:underline}.page .bestln .sub{font-size:14px!important;color:#34474E}.page p.btn-mc{font-size:13px!important;font-weight:700;color:#BF0000;text-align:center;margin:6px 0 0}\n'
BEST_BN = {'歯ブラシ・電動歯ブラシ':[('/best/electric-toothbrush/','歯周病専門医が選んだ電動歯ブラシ','結論はソニッケアー。理由と選び方','/sonicare-vs-oralb/sonic-hero.webp'),('/best/toothbrush/','歯周病専門医が選んだ手みがき歯ブラシ','かたさは「ふつう」。歯科医院の定番4本','/toothbrush/brush-hero.webp')],
 '歯間ブラシ・フロス':[('/best/interdental/','歯周病専門医が選んだ歯間ブラシ・フロス','フロスはフロアフロス。サイズの選び方も','/floss-or-interdental-brush/floss-hero.webp')],
 '歯みがき粉・洗口液':[('/best/toothpaste/','歯周病専門医が選んだ歯みがき粉','ふだん使いはスーパースマイル。目的別に4本','/toothpaste-for-gums/paste-hero.webp')]}
def _best_main(me):
    bs = BEST_BN.get(me.CAT)
    if not bs: return None
    if len(bs) > 1:
        t = me.TITLE + me.SLUG
        return bs[0] if any(k in t for k in ('電動','ソニッケアー','オーラルB','electric','sonic')) else bs[1]
    return bs[0]
def best_textlink(me):
    b = _best_main(me)
    if not b: return ''
    u,t,m,_ = b
    return f'<p class="bestln"><span class="mc">＼どれを買うか迷ったら／</span><a href="{u}">{t} →</a><span class="sub">{m}</span></p>'
def with_best(html, me):
    ln = best_textlink(me)
    if not ln: return html
    # 上：「迷ったらこれ」カード（なければ結論の囲み）の直後
    k = -1
    i = html.find('<div class="pick">')
    if i >= 0:
        d = 0; j = i
        for mt in _re.finditer(r'<(/?)div\b', html[i:]):
            d += -1 if mt.group(1) else 1
            if d == 0: k = i + mt.end() + 1; break
    else:
        i = html.find('<div class="box concl">')
        if i >= 0: k = html.find('</ul></div>', i) + len('</ul></div>')
    if k > 0: html = html[:k] + ln + html[k:]
    # 途中：本文のまん中に近い h2 の直前
    hs = [mt.start() for mt in _re.finditer('<h2', html)]
    hs = [h for h in hs if h > k + 200 and 'refs-h' not in html[h:h+30]]
    if len(hs) >= 3:
        mid = len(html) // 2
        h = min(hs[:-1], key=lambda x: abs(x - mid))
        html = html[:h] + ln + html[h:]
    return html
def best_banner(me):
    bs = BEST_BN.get(me.CAT)
    if not bs: return ''
    cards = ''.join(f'<a href="{u}"><span class="bg" style="background-image:url({img})"></span><span class="k">＼どれを買うか迷ったら／</span><span class="t">{t}</span><span class="m">{m} →</span></a>' for u,t,m,img in bs)
    return f'<div class="bestbn">{cards}</div>\n'
def _num(a): return int(''.join(ch for ch in a.__name__ if ch.isdigit()))
def _bg(t): t=t.split('｜')[0]; return {t[i:i+2] for i in range(len(t)-1)}
def related(cur):
    me = [a for a in ALL_ART if a.SLUG == cur][0]
    others = [a for a in ALL_ART if a.SLUG != cur]
    hubs = {'がん治療と口のケア':'/cancer-oral-care-guide/','ペットの歯のケア':'/pet-dental-care-guide/'}
    h = hubs.get(me.CAT, '/daily-oral-care-guide/')
    items = [a for a in others if a.SLUG == h]
    n = _num(me); byn = {_num(a):a for a in others}
    for c in sorted([c for c in CLUSTERS if n in c], key=len):
        if True:
            for k in c:
                if k in byn and byn[k] not in items: items.append(byn[k])
    mb = _bg(me.TITLE)
    rest = sorted([a for a in others if a not in items and a.CAT == me.CAT and a.SLUG not in hubs.values()],
                  key=lambda a: -len(mb & _bg(a.TITLE)))
    items = (items + rest)[:6]
    cards = ''.join(f'<a class="rel" href="{a.SLUG}"><span>{a.TITLE.split("｜")[0]}</span></a>' for a in items)
    return best_banner(me) + f'<h2>あわせて読みたい</h2>\n<div class="rels">{cards}</div>\n'
def with_related(html, cur):
    return html.replace('<h2 class="refs-h">', related(cur) + '<h2 class="refs-h">', 1)

# 記事
import re as _re
CATS = {'歯間ブラシ・フロス':'interdental','歯ブラシ・電動歯ブラシ':'toothbrush','歯みがき粉・洗口液':'toothpaste','舌・入れ歯・マウスピース':'tongue-denture','がん治療と口のケア':'cancer','ペットの歯のケア':'pet'}
CAT_DESC = {'歯間ブラシ・フロス':'歯と歯のすき間のケア。歯間ブラシのサイズ選び、フロスの使い方を歯周病専門医が解説します。',
 '歯ブラシ・電動歯ブラシ':'歯ブラシ・電動歯ブラシの選び方と使い方、毎日のセルフケアの基本を歯周病専門医が解説します。',
 '歯みがき粉・洗口液':'歯みがき粉・マウスウォッシュ・フッ素・ホワイトニングなど、成分で選ぶポイントを歯周病専門医が解説します。',
 '舌・入れ歯・マウスピース':'舌ブラシ、入れ歯・マウスピースのお手入れ、口臭や歯ぎしりのケアを歯周病専門医が解説します。',
 'がん治療と口のケア':'頭や首のがん治療を受けた歯周病専門医が、治療前・治療中・治療後の口と体のケアを、自身の経験と研究をもとに解説します。',
 'ペットの歯のケア':'犬と猫の歯みがき、歯石取りの費用、デンタルガムや口臭チェックまで。愛犬ペリオとの経験をもとに歯周病専門医が解説します。'}
HUB = {'がん治療と口のケア':'/cancer-oral-care-guide/','ペットの歯のケア':'/pet-dental-care-guide/'}
def cat_url(c): return f'/category/{CATS[c]}/'
def iso(a): return getattr(a,'ISO','2026-12-03')
def article_ld(a, hero):
    url=URL+a.SLUG
    art={"@type":"Article","@id":url+"#article","headline":a.TITLE.split('｜')[0],"name":a.TITLE,"description":a.DESC,
      "datePublished":iso(a),"dateModified":getattr(a,'MOD',iso(a)),"inLanguage":"ja",
      "author":{"@type":"Person","name":"歯周病専門医","jobTitle":"日本歯周病学会 歯周病専門医","url":URL+"/writer/"},
      "publisher":{"@type":"Organization","name":"株式会社Sand Bank","url":URL+"/about/","logo":{"@type":"ImageObject","url":URL+"/ogp.jpg"}},
      "mainEntityOfPage":url,"articleSection":a.CAT}
    if hero: art["image"]=hero
    bc={"@type":"BreadcrumbList","itemListElement":[
      {"@type":"ListItem","position":1,"name":SITE,"item":URL+"/"},
      {"@type":"ListItem","position":2,"name":a.CAT,"item":URL+cat_url(a.CAT)},
      {"@type":"ListItem","position":3,"name":a.TITLE.split('｜')[0],"item":url}]}
    return {"@context":"https://schema.org","@graph":[art,bc]}
def crumb(a):
    return f'<nav class="note" aria-label="パンくずリスト" style="margin-top:20px"><a href="/">デンタルケア図鑑</a> ＞ <a href="{cat_url(a.CAT)}">{a.CAT}</a></nav>'

CSS += '.page .intro{display:flex;gap:12px;align-items:center;border-bottom:1px dashed #D9CFB8;padding:0 0 16px;margin:0 0 20px}.page .intro img{flex:0 0 44px;width:44px;height:44px;border-radius:50%}.page .intro p{margin:0;font-size:15px!important;line-height:1.75;color:#34474E}.page .intro b{color:#13262E}\n'
ID_POOL = {
 'default': ['日本歯周病学会の歯周病専門医です。','歯ぐきの病気を専門に診ている、歯周病専門医です。','ふだんは歯科医院で、歯周病の治療をしている専門医です。','患者さんに合わせて、歯ブラシや道具を選んで提案している歯周病専門医です。','歯科医院で院長をしている、歯周病専門医です。','歯周病専門医として、患者さんのセルフケアの相談にのっています。','歯周病を専門にしている歯科医師です。','これまでに数千人に歯みがきを指導してきた、歯周病専門医です。','歯周病専門医として、これまで数千人の患者さんに歯みがきを教えてきました。'],
 'がん治療と口のケア': ['自分自身も、頭や首のがん治療を受けた歯周病専門医です。','歯周病専門医で、私自身も頭頸部のがんの治療を経験しました。','頭や首のがん治療を、患者として経験した歯周病専門医です。','歯科医師として口のケアを教える側でしたが、がん治療では自分が患者になりました。','頭や首の放射線治療を、自分で受けた歯周病専門医です。','放射線と抗がん剤の治療を、自分で受けた歯周病専門医です。','歯周病専門医です。頭頸部のがんの治療を受け、口のトラブルを自分の体で知りました。'],
 'ペットの歯のケア': ['歯周病専門医です。愛犬の名前は、歯周病を英語でいう「ペリオ」と同じです。','チワワのペリオ（歯周病の英語「ペリオ」と同じ名前）と暮らす、歯周病専門医です。','人の歯ぐきを専門に診ている歯科医師で、愛犬ペリオの飼い主です。'],
}
def _pick_id(me):
    pool = ID_POOL.get(me.CAT, ID_POOL['default'])
    n = _num(me) if hasattr(me,'__name__') else sum(ord(c) for c in me.SLUG)
    return pool[n % len(pool)]
def _exp_line(html):
    for m in _re.finditer(r'<p class="who">[^<]*</p><p>(.*?)</p>', html):
        t = _re.sub('<[^>]+>','',m.group(1))
        if any(k in t for k in ('私','わたし','自分','使ったこと','使って','使い')):
            sents = [x+'。' for x in t.split('。') if x.strip()]
            out = ''
            for x in sents:
                if len(out)+len(x) > 70: break
                out += x
            return out or sents[0]
    return ''
EXP_OVERRIDE = {
 '/toothbrush/': '私が使っているのは、Ciメディカルの700シリーズです。かたさは「ふつう」で毛足が長く、長い毛と短い毛がまざったタイプ。似たかたさなら、なんでもいいと思っています。',
 '/interdental-brush/': '私自身は、歯間ブラシは基本「4S」を使っています。それ以外のところは、フロスを使うようにしています。',
 '/toothpaste-for-gums/': '市販品なら、けっこうスッキリするNONIOが好きです。専門的なものならスーパースマイル。歯の表面の膜（ペリクル）からはがして、有効成分がしみこみやすくなるからです。',
 '/cheap-electric-toothbrush/': '安い電動歯ブラシは、使う意味がないと思いました。電動ならなんでもいいわけではありません。電池のもちも悪く、振動も弱いです。',
 '/whitening-toothpaste/': '私はスーパースマイルを使っています。歯の表面がすごくツルツルになり、光の乱反射が減ってきれいに見えます。歯科衛生士の妻は、歯科専用のリナメルがお気に入りです。',
 '/home-whitening-kit/': '市販のキットは、意味がないと思っています。LEDは薬剤を活性化させるためのもので、波長が合わなければ効きません。シートも歯並びに合わず、薬剤がむだになります。',
 '/implant-care/': 'インプラントには、スーパーフロスとフロアフロスをすすめています。フロアフロスは溝に入れても痛くなく、前後に動かすと本当にツルツルになります。',
 '/xylitol-gum/': 'キシリトールガムは毎日かんでいます。むし歯予防に加えて、放射線治療で口が乾くようになったので、唾液を出すためでもあります。',
 '/probiotics-periodontitis/': '乳酸菌のサプリだけで歯周病は防げません。でも補助としては、積極的に使ったほうがいいと思います。私自身も、腸内細菌を意識してサプリや食物繊維をとっています。',
 '/coffee-wine-stain/': 'だらだら飲み続けないようにしています。コーヒーなら、最後に水を飲みます。飲んですぐの歯みがきはしません。食後の余韻も大事ですから。',
 '/toothbrush-replacement/': '私は、歯ブラシを1か月に1回交換しています。毛先が開いてきたときや、気分を一新したいときにもかえます。',
 '/when-to-brush/': '私は朝・昼・晩にみがいています。職場には手みがき、家には電動歯ブラシを置いて、交互に使っています。フロスも毎日です。',
 '/tartar-removal/': '歯周病専門医の私でも、自宅では歯石を取れません。いつも歯科衛生士の妻に取ってもらっています。それがいちばん確実です。',
 '/gum-massage/': '歯科衛生士の妻は、メインテナンスのときにジェルで歯ぐきマッサージをしています。患者さんに気持ちいいと評判です。',
 '/gum-bleeding/': '歯ぐきから血が出て来られた方には、まず「精密な歯周病の検査をしましょう」とお伝えしています。',
 '/periodontitis-self-check/': '私は、歯周病は生活習慣病だと考えています。だからこそ、検査を適切な施設で受けてください。',
 '/diabetes-periodontitis/': '糖尿病も歯周病も、どちらも生活習慣病だと考えています。両方の検査を、それぞれ適切な施設で受けましょう。',
 '/peri-implantitis-signs/': 'インプラント周囲炎は、歯周病より進行が早く、炎症も広がりやすい傾向があります。とにかく早く受診してください。',
 '/daily-oral-care-guide/': '歯ブラシ、舌ブラシ、フロスはマスト。歯みがき粉はスーパースマイルがマストです。',
 '/recommended-oral-care-items/': '私が毎日欠かさないのは、歯ブラシ、舌ブラシ、フロス。歯みがき粉はスーパースマイルです。',
 '/radiation-dry-mouth/': '口が乾いている時期の歯みがき粉は、少し水を加えると泡立つピュオーラの超密着ホイップハミガキがいいと思いました。',
 '/replacement-brush-heads/': '互換品は、振動させると変にビビりました。微妙に寸法が合っていないのだと思います。使っていて気分も上がりません。純正品を使う意味には、気持ちの面もあると思います。',
}
def with_intro(html, me):
    i = html.find('<div class="box concl">')
    if i < 0: return html
    exp = EXP_OVERRIDE.get(me.SLUG) or _exp_line(html)
    box = f'<div class="intro"><img src="/avatar.webp" width="44" height="44" alt=""><p><b>{_pick_id(me)}</b>' + (f'<br>{exp}' if exp else '') + '</p></div>'
    return html[:i] + box + html[i:]

def with_pick(html):
    """結論ボックスの直後に「迷ったらこれ」カード（最初の商品）を入れる"""
    m = _re.search(r'<article class="card shop">(.*?)</article>', html, _re.S)
    i = html.find('<div class="box concl">')
    if not m or i < 0: return html
    j = html.find('</ul></div>', i)
    if j < 0: return html
    c = m.group(1)
    img = _re.search(r'<img src="([^"]+)"', c)
    nm = _re.search(r'<h3><a href="([^"]+)"[^>]*>(.*?)</a></h3>', c)
    az = _re.search(r'class="btn-amz" href="([^"]+)"', c)
    if not nm: return html
    R = 'target="_blank" rel="sponsored nofollow noopener"'
    pic = f'<a class="pick-pic" href="{nm.group(1)}" {R}><img src="{img.group(1)}" width="300" height="300" alt="{nm.group(2)}の商品写真"></a>' if img else ''
    btn = f'<a class="btn-rk" href="{nm.group(1)}" {R}>楽天で見る</a>' + (f'<a class="btn-amz" href="{az.group(1)}" {R}>Amazonで見る</a>' if az else '')
    box = (f'<div class="pick">{pic}<div class="pick-body"><p class="pick-h">迷ったらこれ</p>'
           f'<p class="pick-n"><a href="{nm.group(1)}" {R}>{nm.group(2)}</a></p>'
           f'<p class="pick-s">専門医がまずすすめるひとつです。</p><p class="btn-mc">＼在庫と今の価格をチェック／</p><div class="shop-btns">{btn}</div></div></div>')
    k = j + len('</ul></div>')
    return html[:k] + box + html[k:]

def hero_of(a):
    return URL+a.SLUG+a.PFX+'-hero.webp' if os.path.exists(os.path.join(os.path.dirname(__file__),'img',a.PFX+'-hero.webp')) else None
if not hasattr(A1,'PFX'): A1.PFX='interdental'
if not hasattr(A1,'ISO'): A1.ISO='2026-12-03'
for M in [A1]+MORE:
    hero = hero_of(M)
    write(M.SLUG, head(M.TITLE, M.DESC, M.SLUG, article_ld(M,hero), hero, 'article') + f'<main class="narrow page">\n{crumb(M)}\n<h1>{M.TITLE}</h1>\n{with_related(with_best(with_pick(with_intro(M.body(), M)), M), M.SLUG)}\n</main>\n' + FOOT)
    for f in os.listdir(os.path.join(os.path.dirname(__file__),'img')):
        if f.startswith(M.PFX+'-'): shutil.copy(os.path.join(os.path.dirname(__file__),'img',f), os.path.join(OUT,M.SLUG.strip('/'),f))

# カテゴリページ
for c,sl in CATS.items():
    arts=[a for a in [A1]+MORE if a.CAT==c]
    hub=HUB.get(c)
    if hub: arts=sorted(arts,key=lambda a:a.SLUG!=hub)
    items=''.join(f'<a class="rel" href="{a.SLUG}"><span>{a.TITLE.split("｜")[0]}</span></a>' for a in arts)
    ldc={"@context":"https://schema.org","@graph":[{"@type":"CollectionPage","name":c,"description":CAT_DESC[c],"url":URL+cat_url(c),"inLanguage":"ja"},
      {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":SITE,"item":URL+"/"},{"@type":"ListItem","position":2,"name":c,"item":URL+cat_url(c)}]},
      {"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"url":URL+a.SLUG} for i,a in enumerate(arts)]}]}
    write(cat_url(c), head(f'{c}の記事一覧', CAT_DESC[c], cat_url(c), ldc) + f'<main class="narrow page">\n<nav class="note" aria-label="パンくずリスト" style="margin-top:20px"><a href="/">デンタルケア図鑑</a> ＞ {c}</nav>\n<h1>{c}</h1>\n<p>{CAT_DESC[c]}</p>\n<p class="note">{len(arts)}本の記事</p>\n<div class="rels">{items}</div>\n</main>\n' + FOOT)

# 404 と robots / sitemap
write('/404', head('ページが見つかりません', 'お探しのページは見つかりませんでした。', '/404/') +
      '<main class="narrow page"><h1>ページが見つかりません</h1><p>お探しのページは、移動したか、なくなった可能性があります。</p><p><a href="/">トップページへ戻る</a></p></main>\n' + FOOT)
shutil.move(os.path.join(OUT,'404','index.html'), os.path.join(OUT,'404.html')); os.rmdir(os.path.join(OUT,'404'))
with open(os.path.join(OUT,'robots.txt'),'w') as f:
    f.write(f'User-agent: *\nAllow: /\n\nSitemap: {URL}/sitemap.xml\n')
LM = {M.SLUG:getattr(M,'MOD',M.ISO) for M in [A1]+MORE}
latest = max(LM.values())
paths = ['/'] + [M.SLUG for M in [A1]+MORE] + [cat_url(c) for c in CATS] + ['/best/']+[_p for _p,_t,_d,_b in BP.PAGES]+['/writer/','/about/','/contact/','/ad-policy/','/privacy/','/disclaimer/']
with open(os.path.join(OUT,'sitemap.xml'),'w') as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
            ''.join(f'<url><loc>{URL}{p}</loc><lastmod>{LM.get(p,latest)}</lastmod></url>\n' for p in paths) + '</urlset>\n')
for fn in ['favicon.svg','dental-hero.jpg','avatar.webp','perio-avatar.webp','ogp.jpg','google427d9ee414d29752.html']:
    shutil.copy(os.path.join(os.path.dirname(__file__),fn), OUT)
print('ok')
