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
    return f'<p class="meta">{date}　｜　書いた人：歯周病専門医</p>'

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
