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

# 楽天の商品URL → AmazonのASIN（商品ページに直接リンク）
ASIN = {
 'https://item.rakuten.co.jp/book/18754524/':'4478123934',
 'https://item.rakuten.co.jp/fukuryusen/pele-sacks/':'B09R1HT9WK',
 'https://item.rakuten.co.jp/enone-store/ora-b001/':'B0C1JMVFS1',
 'https://item.rakuten.co.jp/petwill30/pw00100009881/':'B0B5Q22R7G',
 'https://item.rakuten.co.jp/ms-store21/4582377646273-1/':'B010S5YSPY',
 'https://item.rakuten.co.jp/enone-store/ore-paste/':'B09VXGP3RN',
 'https://item.rakuten.co.jp/dog-penet/j11031-set/':'B09WGCYT7C',
 'https://item.rakuten.co.jp/premium-asuka/pz-001/':'B00C8RLXF4',
 'https://item.rakuten.co.jp/ms-store21/4512063150012-1/':'B079ZND1WC',
 'https://item.rakuten.co.jp/bellelune/pw00100009882/':'B0B5Q6KZ2P',
 'https://item.rakuten.co.jp/fuji-ef/4580287540759/':'B003VLTE2A',
 'https://item.rakuten.co.jp/wwpc/4535023303266/':'B08B6LZJ3C',
 'https://item.rakuten.co.jp/petech/015378/':'B00F3WT1HS',
 'https://item.rakuten.co.jp/kelly-s/10002814/':'B0H46Q3CL1',
 'https://item.rakuten.co.jp/rakuten24/9421023628162/':'B07SQ79HSQ',
 'https://item.rakuten.co.jp/livingut/4580244680702/':'B0D9XZ5MQF',
 'https://item.rakuten.co.jp/sundrug/4987035576228/':'B0038BB13S',
 'https://item.rakuten.co.jp/ksdenki/4550719178317/':'B0H5BKLQR9',
 'https://item.rakuten.co.jp/rakuten24/4968760602673/':'B0C6GMLM1D',
 'https://item.rakuten.co.jp/sundrug/4987072034354/':'B01LYHXR6V',
 'https://item.rakuten.co.jp/book/17271717/':'B0B75RC9C3',
 'https://item.rakuten.co.jp/r-kojima/4975479404016/':'B09GRWD72M',
 'https://item.rakuten.co.jp/life-rhythm/ne-c28/':'B002TK7N4U',
 'https://item.rakuten.co.jp/rakuten24/4901616009042/':'B007KSZRG2',
 'https://item.rakuten.co.jp/hoodluck/newhattan-3071/':'B08H87JHDD',
 'https://item.rakuten.co.jp/sundrug/4987206622778/':'B004XLJEOK',
 'https://item.rakuten.co.jp/iiha/20001099/':'B0D35LSKNQ',
 'https://item.rakuten.co.jp/enisey/20251029015941_210/':'B08R877KVS',
 'https://item.rakuten.co.jp/icockaden/mxn63ja/':'B0DK467P86',
 'https://item.rakuten.co.jp/premoa/4986773255587/':'B0G51XWPHV',
 'https://item.rakuten.co.jp/sundrug/4987035576402/':'B01C6LEH8G',
 'https://item.rakuten.co.jp/elecom/4549550360548/':'B0F44764Y1',
 'https://item.rakuten.co.jp/pycno/kelo-cote/':'B004Q1QKGW',
 'https://item.rakuten.co.jp/rakuten24/88408/':'B09HWHYMJQ',
 'https://item.rakuten.co.jp/life-rhythm/hcr-6900t-m/':'B0854HZTRX',
 'https://item.rakuten.co.jp/minto-phm/kfc01m71m8xg/':'B01M71M8XG',
 'https://item.rakuten.co.jp/rakuten24/s001190226163/':'B002M3UD64',
 'https://item.rakuten.co.jp/rakuten24/4901301413666/':'B0BT98ZQGG',
 'https://item.rakuten.co.jp/biccamera/4951272037286/':'B0HGPRMD4X',
 'https://item.rakuten.co.jp/elifestore/moldex-mt-10/':'B015VY2TQW',
 'https://item.rakuten.co.jp/rakuten24/4901548603998/':'B002L1609Q',
 'https://item.rakuten.co.jp/pole/ex00001/':'B06VY3KP98',
 'https://item.rakuten.co.jp/rakuten24/4902705042278/':'B0982LYF7V',
 'https://item.rakuten.co.jp/rakuten24/4902380211761/':'B075741513',
 'https://item.rakuten.co.jp/harvest/90463/':'B00IP21VDK',
 'https://item.rakuten.co.jp/braunhousehold/0x22111564/':'B0FTMR59ZY',
 'https://item.rakuten.co.jp/rakuten24/e535922h/':'B079Y6SGJ4',
 'https://item.rakuten.co.jp/kubarahonke/7958118236262/':'B00UG9X98U',
 'https://item.rakuten.co.jp/drugwakuwaku/wakuwaku_01201/':'B0B3RLJ8Q5',
 'https://item.rakuten.co.jp/officekanna/4548161163241/':'B00518BXWU',
 'https://item.rakuten.co.jp/biogaiajapan/pd30tabx1/':'B0GYX5HM6F',
 'https://item.rakuten.co.jp/casora/oneshotpro/':'B0G5Z691NX',
 'https://item.rakuten.co.jp/creidea-coms/10002767/':'B0D11RFRFQ',
 'https://item.rakuten.co.jp/d-fit/1680/':'B00CFBXN8I',
 'https://item.rakuten.co.jp/d-fit/hhhh57/':'B015E3BUD8',
 'https://item.rakuten.co.jp/d-fit/pppp25/':'B0999FKM84',
 'https://item.rakuten.co.jp/iiha/20000030/':'B01E6KAU2C',
 'https://item.rakuten.co.jp/iiha/22000361/':'B09SPPMMHX',
 'https://item.rakuten.co.jp/kkpli/oralb-superfloss1/':'B000KHTF2C',
 'https://item.rakuten.co.jp/officekanna/kodomo3set-eraberu/':'B005PKTE3E',
 'https://item.rakuten.co.jp/panasonic-store/ew-dp38-w/':'B0FKGDGZLJ',
 'https://item.rakuten.co.jp/philips-japan/hx4031-24/':'B0GR94N3HC',
 'https://item.rakuten.co.jp/philips-japan/hx6063/':'B07F9T419D',
 'https://item.rakuten.co.jp/r-kojima/8710103997993/':'B09KTGN184',
 'https://item.rakuten.co.jp/rakuten24/593486/':'B003B2CCPU',
 'https://item.rakuten.co.jp/sg-line/shikien-sita-w1-premium-3/':'B001893ED2',
}
def amzu(name, u):
    a = ASIN.get(u)
    return f'https://www.amazon.co.jp/dp/{a}?tag={AMAZON_TAG}' if a else amz(name)

def pr():
    return '<p class="pr">この記事には広告（楽天アフィリエイト・Amazonアソシエイト）が含まれています。紹介する商品は、歯周病専門医の考えで選んでいます。</p>'

# 楽天の商品画像（楽天アフィリエイトの商品リンクと同じ thumbnail.image.rakuten.co.jp を使う）
PIMG = {
 'https://item.rakuten.co.jp/r-kojima/4975479404016/': '@0_mall/r-kojima/cabinet/n0000000466/4975479404016_1.jpg',
 'https://item.rakuten.co.jp/life-rhythm/ne-c28/': '@0_mall/life-rhythm/cabinet/item01/ne-c28.jpg',
 'https://item.rakuten.co.jp/rakuten24/4901616009042/': '@0_mall/rakuten24/cabinet/042/4901616009042.jpg',
 'https://item.rakuten.co.jp/hoodluck/newhattan-3071/': '@0_mall/hoodluck/cabinet/08083315/newhattan-3071.jpg',
 'https://item.rakuten.co.jp/edgecity/110200/': '@0_mall/edgecity/cabinet/watch/110200-mo01-2022--.jpg',
 'https://item.rakuten.co.jp/rakuten24/4968760602673/': '@0_mall/rakuten24/cabinet/673/4968760602673.jpg',
 'https://item.rakuten.co.jp/sundrug/4987072034354/': '@0_mall/sundrug/cabinet/3/4987072034354x3.jpg',
 'https://item.rakuten.co.jp/book/17271717/': '@0_mall/book/cabinet/0095/0810073610095_1_3.jpg',
 'https://item.rakuten.co.jp/pldesign/bst200/': '@0_mall/pldesign/cabinet/11053875/11053879/teiki_1.jpg',
 'https://item.rakuten.co.jp/sundrug/4987035576228/': '@0_mall/sundrug/cabinet/202502_3/4987035576228.jpg',
 'https://item.rakuten.co.jp/tuzukiya/a28-42470/': '@0_mall/tuzukiya/cabinet/0/1/440/a28-42470.jpg',
 'https://item.rakuten.co.jp/ksdenki/4550719178317/': '@0_mall/ksdenki/cabinet/images/n0000000050/4550719178317_1.jpg',
 'https://item.rakuten.co.jp/kelly-s/10002814/': '@0_mall/kelly-s/cabinet/2023/aimgrc0076548929.jpg',
 'https://item.rakuten.co.jp/rakuten24/9421023628162/': '@0_mall/rakuten24/cabinet/162/9421023628162.jpg',
 'https://item.rakuten.co.jp/livingut/4580244680702/': '@0_mall/livingut/cabinet/maker_thermos15/uni464531.jpg',
 'https://item.rakuten.co.jp/wwpc/4535023303266/': '@0_mall/wwpc/cabinet/266/4535023303266.jpg',
 'https://item.rakuten.co.jp/petech/015378/': '@0_mall/petech/cabinet/item6/015378.jpg',
 'https://item.rakuten.co.jp/aniha-petlife/d001/': '@0_mall/aniha-petlife/cabinet/13368473/13390981/ver4/imgrc0153949514.jpg',
 'https://item.rakuten.co.jp/ms-store21/4512063150012-1/': '@0_mall/ms-store21/cabinet/beaudent_top.jpg',
 'https://item.rakuten.co.jp/bellelune/pw00100009882/': '@0_mall/bellelune/cabinet/05470851/05477567/11539298/imgrc0131799023.jpg',
 'https://item.rakuten.co.jp/fuji-ef/4580287540759/': '@0_mall/fuji-ef/cabinet/10221150/4580287540759.jpg',
 'https://item.rakuten.co.jp/ms-store21/4582377646273-1/': '@0_mall/ms-store21/cabinet/manuka_30ml.jpg',
 'https://item.rakuten.co.jp/enone-store/ore-paste/': '@0_mall/enone-store/cabinet/11099995/imgrc0093135254.jpg',
 'https://item.rakuten.co.jp/dog-penet/j11031-set/': '@0_mall/dog-penet/cabinet/greenies/j11031-set.jpg',
 'https://item.rakuten.co.jp/premium-asuka/pz-001/': '@0_mall/premium-asuka/cabinet/pz/pz-001.jpg',
 'https://item.rakuten.co.jp/peppyshop/10000347/': '@0_mall/peppyshop/cabinet/10767323/230517__ra00345.jpg',
 'https://item.rakuten.co.jp/rakuten24/4984937663643/': '@0_mall/rakuten24/cabinet/643/4984937663643.jpg',
 'https://item.rakuten.co.jp/fukuryusen/pele-sacks/': '@0_mall/fukuryusen/cabinet/peletty/08664921/dpsdp.jpg',
 'https://item.rakuten.co.jp/enone-store/ora-b001/': '@0_mall/enone-store/cabinet/11099995/imgrc0098577687.jpg',
 'https://item.rakuten.co.jp/petwill30/pw00100009881/': '@0_mall/petwill30/cabinet/05171219/imgrc0109169162.jpg',
 'https://item.rakuten.co.jp/trend-tech/3700546708541/': '@0_mall/trend-tech/cabinet/item/16/3700546708541_c0.jpg',
 'https://item.rakuten.co.jp/thephage/phage_freestylelibre/': '@0_mall/thephage/cabinet/lb2_kit_x1_badge.jpg',
 'https://item.rakuten.co.jp/rakuten24/75291/': '@0_mall/rakuten24/cabinet/291/75291.jpg',
 'https://item.rakuten.co.jp/rakuten24/73657/': '@0_mall/rakuten24/cabinet/657/73657.jpg',
 'https://item.rakuten.co.jp/ouraring/or5_silver/': '@0_mall/ouraring/cabinet/or5/silver_or5.jpg',
 'https://item.rakuten.co.jp/rakutenmobile-store/apple-watch-s11_zkst2520bk/': '@0_mall/rakutenmobile-store/cabinet/product/apple-watch-series11/zkst2520bk/01.jpg',
 'https://item.rakuten.co.jp/life-rhythm/hcr-750at/': '@0_mall/life-rhythm/cabinet/item01/11845472/hcr-750at_v2.jpg',
 'https://item.rakuten.co.jp/saunanova/sauna-hat-v3/': '@0_mall/saunanova/cabinet/goods-image/sauna-hat/imgrc0098144419.jpg',
 'https://item.rakuten.co.jp/sanokuni-store/rtm3202511/': '@0_mall/sanokuni-store/cabinet/14185754/imgrc0220086207.jpg',
 'https://item.rakuten.co.jp/rakuten24/4901150530712/': '@0_mall/rakuten24/cabinet/712/4901150530712.jpg',
 'https://item.rakuten.co.jp/rakuten24/405199/': '@0_mall/rakuten24/cabinet/199/405199.jpg',
 'https://item.rakuten.co.jp/i-order/10041902/': '@0_mall/i-order/cabinet/tn/2020/10041902.jpg',
 'https://item.rakuten.co.jp/l-plus/7270104-3s/': '@0_mall/l-plus/cabinet/tasya137/7270104-3s.jpg',
 'https://item.rakuten.co.jp/rakuten24/508570/': '@0_mall/rakuten24/cabinet/570/508570.jpg',
 'https://item.rakuten.co.jp/lorelife/h2504c-235/': '@0_mall/lorelife/cabinet/beauty/235/imgrc0109898218.jpg',
 'https://item.rakuten.co.jp/book/18754524/': '@0_mall/book/cabinet/3935/9784478123935_1_2.jpg',
 'https://item.rakuten.co.jp/tuzukiya/a28-42471/': '@0_mall/tuzukiya/cabinet/0/1/440/a28-42471.jpg',
 'https://item.rakuten.co.jp/athlete-med/11314651/': '@0_mall/athlete-med/cabinet/04762204/11314651_rr1.jpg',
 'https://item.rakuten.co.jp/rakutenmobile-store/apple-rm2509012/': '@0_mall/rakutenmobile-store/cabinet/item/apple-rm2509012/main_2606.jpg',
 'https://item.rakuten.co.jp/sokutei/4548736143470/': '@0_mall/sokutei/cabinet/item05/4548736143470.jpg',
 'https://item.rakuten.co.jp/rakuten24/516975/': '@0_mall/rakuten24/cabinet/975/516975.jpg',
 'https://item.rakuten.co.jp/rakuten24/e455691h/': '@0_mall/rakuten24/cabinet/014/4523062001014.jpg',
 'https://item.rakuten.co.jp/cosmeavenue/4971710622522-mf/': '@0_mall/cosmeavenue/cabinet/11185154/4971710622522.jpg',
 'https://item.rakuten.co.jp/yamayuu/orim-tha/': '@0_mall/yamayuu/cabinet/01023319/02707641/05423431/orim-that_sam01.jpg',
 'https://item.rakuten.co.jp/you-life-code/gh4300/': '@0_mall/you-life-code/cabinet/02693376/imabari/taoruboushi/gh4300-m-hc.jpg',
 'https://item.rakuten.co.jp/ori365/fm2/': '@0_mall/ori365/cabinet/11826680/imgrc0151432041.jpg',
 'https://item.rakuten.co.jp/daiwasyoukayi/w10634-2ps/': '@0_mall/daiwasyoukayi/cabinet/13437350/imgrc0145315606.jpg',
 'https://item.rakuten.co.jp/sulugood/zgc-1/': '@0_mall/sulugood/cabinet/imgrc0121445057.jpg',
 'https://item.rakuten.co.jp/r-aoki/a90_rcp_pajama/': '@0_mall/r-aoki/cabinet/fujita/a90_rcp_pajama/2212006a_thz.jpg',
 'https://item.rakuten.co.jp/a-price/4981325604806/': '@0_mall/a-price/cabinet/pics/vari01/0-4981325604806.jpg',
 'https://item.rakuten.co.jp/tential/bakune-sweat-m_25fw/': '@0_mall/tential/cabinet/13757035/imgrc0142353720.jpg',
 'https://item.rakuten.co.jp/coordinators/lan3281/': '@0_mall/coordinators/cabinet/11646003/11913279/lan3281-01.jpg',
 'https://item.rakuten.co.jp/oralcare-dod/10000141/': '@0_mall/oralcare-dod/cabinet/t/01/86000300_thum01.jpg',
 'https://item.rakuten.co.jp/tsuruha/10118026/': '@0_mall/tsuruha/cabinet/shouhin49/4987138392145.jpg',
 'https://item.rakuten.co.jp/iherb-official/2467/': '@0_mall/iherb-official/cabinet/5973349_01.jpg',
 'https://item.rakuten.co.jp/rakuten24/c022279458077/': '@0_mall/rakuten24/cabinet/619/4987035262619.jpg',
 'https://item.rakuten.co.jp/n-bzaar/01404123/': '@0_mall/n-bzaar/cabinet/01810500.jpg',
 'https://item.rakuten.co.jp/kenko-depart/020001/': '@0_mall/kenko-depart/cabinet/gazou6/09048126/020001.jpg',
 'https://item.rakuten.co.jp/2023liac/welconcl-2639-1167/': '@0_mall/2023liac/cabinet/13060057/concool-mouse-01.jpg',
 'https://item.rakuten.co.jp/yoshiidenki/zccn-stm/': '@0_mall/yoshiidenki/cabinet/14426756/14426802/zccn-stm_5000off.jpg',
 'https://item.rakuten.co.jp/dentalfirst/systema-44-10/': '@0_mall/dentalfirst/cabinet/13277123/13320239/13391940/systema-44-10.jpg',
 'https://item.rakuten.co.jp/dentalfirst/ruscello-b20-5/': '@0_mall/dentalfirst/cabinet/13277123/13320239/13320508/ruscello-b20-5.jpg',
 'https://item.rakuten.co.jp/oralcare-dod/13032011/': '@0_mall/oralcare-dod/cabinet/t/01/13032011_thum01.jpg',
 'https://item.rakuten.co.jp/rakuten24/74355/': '@0_mall/rakuten24/cabinet/355/74355.jpg',
 'https://item.rakuten.co.jp/kzstore/4571195651699-10/': '@0_mall/kzstore/cabinet/amayahoo/10812595/4571195651699-10.jpg',
 'https://item.rakuten.co.jp/irodoripharmacy/rinamel-home50g/': '@0_mall/irodoripharmacy/cabinet/13932298/rinamel-home50g.jpg',
 'https://item.rakuten.co.jp/dentalfirst/ruscellofloss-200-01/': '@0_mall/dentalfirst/cabinet/13277123/13318316/13318612/ruscellofloss-200-01.jpg',
 'https://item.rakuten.co.jp/auc-garlic/inurinn500m/': '@0_mall/auc-garlic/cabinet/inurin/r-inurin_500m.jpg',
 'https://item.rakuten.co.jp/taiyo-labo-shop/271856_1_0/': '@0_mall/taiyo-labo-shop/cabinet/otameshi/imgrc0100780167.jpg',
 'https://item.rakuten.co.jp/2023liac/amora-2639-1320/': '@0_mall/2023liac/cabinet/13060057/amora-01.jpg',
 'https://item.rakuten.co.jp/icockaden/mxn63ja/': '@0_mall/icockaden/cabinet/202410/mxn63ja.jpg',
 'https://item.rakuten.co.jp/sundrug/4987206622778/': '@0_mall/sundrug/cabinet/202501_7/4987206622778.jpg',
 'https://item.rakuten.co.jp/iiha/20001099/': '@0_mall/iiha/cabinet/interdentalbrush/tepe/specialcare5-min.jpg',
 'https://item.rakuten.co.jp/enisey/20251029015941_210/': '@0_mall/enisey/cabinet/r_2025030241/20251029015941_210_1.jpg',
 'https://item.rakuten.co.jp/premoa/4986773255587/': '@0_mall/premoa/cabinet/pics/1214/4986773255587.jpg',
 'https://item.rakuten.co.jp/sundrug/4987035576402/': '@0_mall/sundrug/cabinet/banar/4987035576402.jpg',
 'https://item.rakuten.co.jp/elecom/4549550360548/': '@0_mall/elecom/cabinet/s500_28/ect-3920bk_03r.jpg',
 'https://item.rakuten.co.jp/faburikkuandokyuto/4544742903497/': '@0_mall/faburikkuandokyuto/cabinet/12764335/4544742903497_0f.jpg',
 'https://item.rakuten.co.jp/nishiki/66068/': '@0_mall/nishiki/cabinet/mens/54204_0a.jpg',
 'https://item.rakuten.co.jp/kenko-fan/151304/': '@0_mall/kenko-fan/cabinet/breauty_health/05838484/05931820/151304-501.jpg',
 'https://item.rakuten.co.jp/pycno/kelo-cote/': '@0_mall/pycno/cabinet/kelo-cote/67010_2toku2.jpg',
 'https://item.rakuten.co.jp/rakuten24/88408/': '@0_mall/rakuten24/cabinet/408/88408.jpg',
 'https://item.rakuten.co.jp/life-rhythm/hcr-6900t-m/': '@0_mall/life-rhythm/cabinet/04971590/12383171/hcr-6900t-m_c_v2.jpg',
 'https://item.rakuten.co.jp/garmin/010-02863-80/': '@0_mall/garmin/cabinet/newlp/2024/forerunner165/imgrc0128362831.jpg',
 'https://item.rakuten.co.jp/minto-phm/kfc01m71m8xg/': '@0_mall/minto-phm/cabinet/rakutenpic/systempic123/b01m71m8xg-00.jpg',
 'https://item.rakuten.co.jp/matsukiyo/4956622110367/': '@0_mall/matsukiyo/cabinet/d0033/4956622110367_1.jpg',
 'https://item.rakuten.co.jp/rakuten24/s001190226163/': '@0_mall/rakuten24/cabinet/009/4534551101009.jpg',
 'https://item.rakuten.co.jp/rakuten24/4901301413666/': '@0_mall/rakuten24/cabinet/666/4901301413666.jpg',
 'https://item.rakuten.co.jp/biccamera/4951272037286/': '@0_mall/biccamera/cabinet/product/18547/00000015399405_a01.jpg',
 'https://item.rakuten.co.jp/elifestore/moldex-mt-10/': '@0_mall/elifestore/cabinet/gazou1/moldex-mt-10_c0.jpg',
 'https://item.rakuten.co.jp/rakuten24/4901548603998/': '@0_mall/rakuten24/cabinet/998/4901548603998.jpg',
 'https://item.rakuten.co.jp/pole/ex00001/': '@0_mall/pole/cabinet/stretchpole/exseries01navy.jpg',
 'https://item.rakuten.co.jp/rakuten24/4902705042278/': '@0_mall/rakuten24/cabinet/278/4902705042278.jpg',
 'https://item.rakuten.co.jp/rakuten24/4902380211761/': '@0_mall/rakuten24/cabinet/761/4902380211761.jpg',
 'https://item.rakuten.co.jp/harvest/90463/': '@0_mall/harvest/cabinet/life/06107902/3g.jpg',
 'https://item.rakuten.co.jp/braunhousehold/0x22111564/': '@0_mall/braunhousehold/cabinet/ss06618479/item/12333149/mq50001m_01.jpg',
 'https://item.rakuten.co.jp/rakuten24/e535922h/': '@0_mall/rakuten24/cabinet/102/4902777302102.jpg',
 'https://item.rakuten.co.jp/kubarahonke/7958118236262/': '@0_mall/kubarahonke/cabinet/items1764837241/imgrc0207859462.jpg',
 'https://item.rakuten.co.jp/drugwakuwaku/wakuwaku_01201/': '@0_mall/drugwakuwaku/cabinet/shouhin2/wakuwaku_01201.jpg',
 'https://item.rakuten.co.jp/officekanna/4548161163241/': '@0_mall/officekanna/cabinet/12162853/compass1751246849.jpg',
 'https://item.rakuten.co.jp/biogaiajapan/pd30tabx1/': '@0_mall/biogaiajapan/cabinet/11158270/13690438/imgrc0204654137.jpg',
 'https://item.rakuten.co.jp/r-kojima/8710103997993/': '@0_mall/r-kojima/cabinet/n0000000514/8710103997993_1.jpg',
 'https://item.rakuten.co.jp/panasonic-store/ew-dp38-w/': '@0_mall/panasonic-store/cabinet/banner/12923490/ew-dp38_main007.jpg',
 'https://item.rakuten.co.jp/casora/oneshotpro/': '@0_mall/casora/cabinet/oneshotlp2_01.jpg',
 'https://item.rakuten.co.jp/creidea-coms/10002767/': '@0_mall/creidea-coms/cabinet/dailyuse/4901080589217-m.jpg',
 'https://item.rakuten.co.jp/d-fit/1680/': '@0_mall/d-fit/cabinet/wb_logo_4/00052.jpg',
 'https://item.rakuten.co.jp/d-fit/hhhh57/': '@0_mall/d-fit/cabinet/itemimg01/hhhh57_sam.jpg',
 'https://item.rakuten.co.jp/d-fit/pppp25/': '@0_mall/d-fit/cabinet/13453622/pppp25_sam.jpg',
 'https://item.rakuten.co.jp/iiha/20000030/': '@0_mall/iiha/cabinet/toothbrush/oralcare/plautset.jpg',
 'https://item.rakuten.co.jp/iiha/22000361/': '@0_mall/iiha/cabinet/toothpaste/lion/checkupstd2.jpg',
 'https://item.rakuten.co.jp/kkpli/oralb-superfloss1/': '@0_mall/kkpli/cabinet/shohin04/compass1750387319.jpg',
 'https://item.rakuten.co.jp/officekanna/10005439/': '@0_mall/officekanna/cabinet/12162853/compass1749433867.jpg',
 'https://item.rakuten.co.jp/officekanna/kodomo3set-eraberu/': '@0_mall/officekanna/cabinet/12162853/compass1782544684.jpg',
 'https://item.rakuten.co.jp/philips-japan/hx4031-24/': '@0_mall/philips-japan/cabinet/item3/hx4031-24.jpg',
 'https://item.rakuten.co.jp/philips-japan/hx6063/': '@0_mall/philips-japan/cabinet/item3/hx60631.jpg',
 'https://item.rakuten.co.jp/rakuten24/593486/': '@0_mall/rakuten24/cabinet/486/593486.jpg',
 'https://item.rakuten.co.jp/sg-line/shikien-sita-w1-premium-3/': '@0_mall/sg-line/cabinet/12089474/12280989/imgrc0138372633.jpg',
 'https://item.rakuten.co.jp/iiha/24000182/': '@0_mall/iiha/cabinet/dentalfloss/tepe/idborg01-min.jpg',
 'https://item.rakuten.co.jp/m4-magic/gcshikanset-1/': '@0_mall/m4-magic/cabinet/gc/toothbrush/interdentalbrush/interdentalbrush1set.jpg',
}
def pimg(u):
    k = PIMG.get(u)
    return f'https://thumbnail.image.rakuten.co.jp/{k}?_ex=300x300' if k else ''

def plink(text, url):
    """本文中の商品名を、楽天の商品ページへのリンクにする"""
    return f'<a class="plink" href="{rk(url)}" target="_blank" rel="sponsored nofollow noopener">{text}</a>'

def shop(items):
    """items: [(商品名, ひとこと, 楽天の商品URL)]"""
    cards = ''
    for n, d, u in items:
        im = pimg(u)
        pic = (f'<a class="shop-pic" href="{rk(u)}" target="_blank" rel="sponsored nofollow noopener">'
               f'<img src="{im}" width="300" height="300" alt="{n}の商品写真" loading="lazy"></a>') if im else ''
        cards += (f'<article class="card shop">{pic}<div class="shop-body"><h3><a href="{rk(u)}" target="_blank" rel="sponsored nofollow noopener">{n}</a></h3><p>{d}</p>'
                  f'<p class="btn-mc">＼在庫と今の価格をチェック／</p><div class="shop-btns"><a class="btn-rk" href="{rk(u)}" target="_blank" rel="sponsored nofollow noopener">楽天で見る</a>'
                  f'<a class="btn-amz" href="{amzu(n, u)}" target="_blank" rel="sponsored nofollow noopener">Amazonで見る</a></div></div></article>')
    return f'<div class="cards shops">{cards}</div>'


def perio(text):
    return f'<div style="display:flex;align-items:center;gap:14px;border:1px solid #E4DBC8;border-radius:12px;padding:12px 16px;margin:16px 0;background:#fff"><img src="/perio-avatar.webp" width="72" height="72" alt="チワワのペリオのイラスト" style="width:72px;height:72px;border-radius:50%;flex:0 0 72px"><p style="margin:0;font-size:16px !important"><b>ペリオ</b>（6歳・チワワ）<br>{text}</p></div>'
