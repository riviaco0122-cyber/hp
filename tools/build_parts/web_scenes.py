# -*- coding: utf-8 -*-
# build.py の一部：集客・採用の詳しいページで共通に使う、見本の画像と実績の棒。単独では動かない。見た目は css/service.css。
#
# 決まり（docs/service-pages/scoring.md 1-3b・1-3c、docs/design-guide.md）
#   ・そのメニューで届くもの・お客様の場面・作業の中身を、ページごとに違う絵で見せる。同じ部品の並べ替えにしない
#   ・会社・店・人・場所はすべて架空（みどり浜市の、のき葉工務店・旅館 みなも坂・喫茶 ひるね舟・ほしみず設備・炭と魚 つゆくさ）。見本には「見本」と、架空であることを添える
#   ・含まれないものを描かない。成果の数字を作らない。当社が支援した例（WEB_CASES）とは、節も見た目も分ける
# ホームページの画面は、tools/samples/ の HTML を shoot.js で撮った画像（images/samples/）。


def pic(name, alt="", pos="50% 50%"):
    """見本の中の写真（軽量版）。飾りでないものだけ alt を書く"""
    webp_variants(name)
    return f'<img src="images/photos/w/{name}-800.webp" alt="{e(alt)}" style="object-position: {pos}" loading="lazy" decoding="async">'


@functools.lru_cache(None)
def sample_size(name):
    from PIL import Image
    return Image.open(os.path.join(OUT, "images/samples", name + ".webp")).size


def shot(name, alt, w=0, h=0, eager=False, cls=""):
    """見本の画像。大きさは画像から読む"""
    if not w:
        w, h = sample_size(name)
    return f'<img{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} src="images/samples/{name}.webp" alt="{e(alt)}" width="{w}" height="{h}" {"fetchpriority" if eager else "loading"}="{"high" if eager else "lazy"}" decoding="async">'


def shot2(name, alt, eager=False):
    """横長の書類・画面。狭い画面では、同じ中身を縦に組んだ「名前-sp」に替える（縮めて読めなくしない）"""
    w, h = sample_size(name + "-sp")
    return f'<picture><source media="(max-width: 899px)" srcset="images/samples/{name}-sp.webp" width="{w}" height="{h}">{shot(name, alt, eager=eager)}</picture>'


def shot_duo(pc, sp, alt):
    """ホームページの見本：パソコンの画面の右下に、スマートフォンの画面を重ねる。トップページの「私たちのメディア」と同じ見せ方（人の指摘 2027-01-01「riviaのホームページみたいな感じで、スマホとPC版を事例に」）。見た目は css/service-site.css の .hp-duo"""
    return f'<span class="hp-duo"><span class="hp-duo__pc">{shot(pc, alt + "（パソコン表示）")}</span><span class="hp-duo__sp">{shot(sp, alt + "（スマートフォン表示）")}</span></span>'


def fig(cls, body, label=""):
    """見本の枠。label は読み上げ用の説明。架空の会社であることは、絵ごとに書かず、ページの終わりに1行だけ書く（web_short.py の sv_next）"""
    return f'<figure class="{cls}"{f" role={chr(34)}group{chr(34)} aria-label={chr(34)}見本：{e(label)}{chr(34)}" if label else ""}>{body}</figure>'


def src_line(key, note=""):
    return proof_src(note or WEB_SURVEY[key]["note"], [survey_source(key)])


# ---------------------------------------------------------------- ホームページ制作
# ---------------------------------------------------------------- Googleマップ対策
# ---------------------------------------------------------------- SEO対策・記事づくり
# ---------------------------------------------------------------- SNS広告
# ---------------------------------------------------------------- SNS運用
# ---------------------------------------------------------------- 採用戦略・計画づくり
# ---------------------------------------------------------------- 採用ホームページ
# ---------------------------------------------------------------- 求人広告・SNS採用広告
def ad_cost_bars(rows, on="介護"):
    """職種ごとの広告費。濃い色は、下の計算で例にする1つだけ（on）。数字は棒の先に書く"""
    full = max(v for _, v in WEB_AD_COST)
    return f'<ol class="sc-cost">{"".join(f"""<li{" class=is-on" if n == on else ""} style="--v: {v / full:.3f}"><span>{e(n)}</span><p>約<b>{v}</b>万円</p></li>""" for n, v in rows)}</ol>'


AD_COST_NOTE = """<ul class="sc-cost__note"><li>当社の手数料は含みません。</li><li>「アルバイト」とある職種のほかは、中途採用の実績です。</li><li>職種ごとに4社以上の実績を集めた、真ん中の値です。地域や時期、求人の内容によって変わり、応募の数をお約束するものではありません。</li></ul>"""


# ---------------------------------------------------------------- 採用代行
