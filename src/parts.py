# 記事2本目以降の共通部品
import os
from article01 import CHK, DOC, voice
IMG = os.path.join(os.path.dirname(__file__), 'img')

def has(prefix, name):
    return os.path.exists(os.path.join(IMG, f'{prefix}-{name}.webp'))

def fig(slug, prefix, name, alt, cap=None, hero=False):
    """画像が img/ にあるときだけ表示。まだ無いときは何も出さない（ChatGPTで作成待ち）"""
    if not has(prefix, name):
        return ''
    attr = 'fetchpriority="high"' if hero else 'loading="lazy"'
    c = f'<figcaption>{cap}</figcaption>' if cap else ''
    cls = 'fig hero' if hero else 'fig'
    return (f'<figure class="{cls}"><img src="{slug}{prefix}-{name}.webp" width="1600" height="900" alt="{alt}" {attr} '
            f'style="width:100%;height:auto;border-radius:12px;display:block">{c}</figure>')

def meta(date):
    return f'<p class="meta">{date}　｜　書いた人：<a href="/writer/">歯周病専門医</a></p>'

def concl(items):
    return '<div class="box concl"><ul>' + ''.join(f'<li>{CHK}<span>{t}</span></li>' for t in items) + '</ul></div>'

def today(items):
    return '<div class="box today"><p class="tip-h">今日からできること</p><ul>' + ''.join(f'<li>{CHK}<span>{t}</span></li>' for t in items) + '</ul></div>'

def consult(text):
    return f'<div class="box consult"><p class="tip-h">歯科医院に相談したほうがいいとき</p><p>{text}</p></div>'

def tip(text, head='ここに注意'):
    return f'<div class="box tip"><p class="tip-h">{head}</p><p>{text}</p></div>'

def steps(items):
    return '<ol class="steps">' + ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in items) + '</ol>'

def refs(items):
    return '<h2 class="refs-h">参考文献</h2>\n<ol class="refs">' + ''.join(f'<li>{r}</li>' for r in items) + '</ol>'

# ---- 楽天アフィリエイト ----
from urllib.parse import quote
RAKUTEN_ID = '5ac5df7e.155284b7.5ac5df7f.0c375ff6'
def rk(url):
    return f'https://hb.afl.rakuten.co.jp/hgc/{RAKUTEN_ID}/?pc={quote(url, safe="")}&m={quote(url, safe="")}'

AMAZON_TAG = 'reworldpeace-22'
def amz(keyword):
    return f'https://www.amazon.co.jp/s?k={quote(keyword)}&tag={AMAZON_TAG}'

def pr():
    return '<p class="pr">この記事には広告（楽天アフィリエイト・Amazonアソシエイト）が含まれています。紹介する商品は、歯周病専門医の考えで選んでいます。</p>'

def shop(items):
    """items: [(商品名, ひとこと, 楽天の商品URL)]"""
    cards = ''.join(
        f'<article class="card shop"><h3>{n}</h3><p>{d}</p>'
        f'<a class="btn-rk" href="{rk(u)}" target="_blank" rel="sponsored nofollow noopener">楽天市場で見る</a>'
        f'<a class="btn-amz" href="{amz(n)}" target="_blank" rel="sponsored nofollow noopener">Amazonで見る</a></article>'
        for n, d, u in items)
    return f'<div class="cards shops">{cards}</div>'
