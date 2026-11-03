"""Turn the verified problem data into the practice page and two Markdown worksheets."""
import html
import json
import re
from collections import Counter
from pathlib import Path

from problems import CATEGORIES, DOMAINS, PROBLEMS

TIERS = {
    1: ("Warm-up", "≈ #1–10"),
    2: ("Core", "≈ #11–18"),
    3: ("Stretch", "≈ #19–25"),
}

# every TeX command the content may use; MathJax's default TeX packages support all of them
KNOWN_MACROS = set("""
frac dfrac tfrac sqrt cdot left right le ge lt gt pi lfloor rfloor binom gcd operatorname
pmod bmod sum dots cdots underline overline angle parallel log circ times equiv neq
lbrace rbrace to min pm tau
""".split())


def _em_width(tex):
    """Rough rendered width of a TeX choice in em, used to pick a compact or wide layout."""
    w, i = 0.0, 0
    while i < len(tex):
        m = re.match(r"\\[dt]?frac", tex[i:])
        if m:
            a, i = _group(tex, i + m.end())
            b, i = _group(tex, i)
            w += 0.7 * max(_em_width(a), _em_width(b)) + 0.24
        elif tex.startswith("\\sqrt", i):
            a, i = _group(tex, i + 5)
            w += _em_width(a) + 0.85
        elif tex.startswith("\\pi", i):
            w, i = w + 0.57, i + 3
        elif tex[i] == "_":
            a, i = _group(tex, i + 1)
            w += 0.7 * _em_width(a)
        elif tex[i] in "+-":
            w += 0.78 if i == 0 else 1.22
            i += 1
        else:
            w += 0.57 if tex[i].isalpha() else 0.5
            i += 1
    return w


def _group(s, i):
    if s[i] != "{":
        return s[i], i + 1
    depth = 0
    for j in range(i, len(s)):
        depth += {"{": 1, "}": -1}.get(s[j], 0)
        if depth == 0:
            return s[i + 1:j], j + 1
    raise ValueError(s)


def is_wide(choices):
    return any(len(c) > 6 if c.startswith("#") else _em_width(c) > 2.7 for c in choices)


def lint_tex(text, where):
    parts = re.split(r"(?<!\\)\$", text)
    assert len(parts) % 2 == 1, f"{where}: unbalanced $ delimiters"
    for math in parts[1::2]:
        depth = 0
        for ch in math:
            depth += {"{": 1, "}": -1}.get(ch, 0)
            assert depth >= 0, f"{where}: unbalanced braces in ${math}$"
        assert depth == 0, f"{where}: unbalanced braces in ${math}$"
        for m in re.findall(r"\\([A-Za-z]+)", math):
            assert m in KNOWN_MACROS, f"{where}: unexpected TeX command \\{m}"
    for m in re.findall(r"\\([A-Za-z]+)", "".join(parts[0::2])):
        raise AssertionError(f"{where}: TeX command \\{m} outside $...$")


def lint_all():
    for c in CATEGORIES:
        lint_tex(c["idea"], c["code"] + " idea")
    for p in PROBLEMS:
        lint_tex(p["q"], p["id"] + " statement")
        lint_tex(p["sol"], p["id"] + " solution")
        for ch in p["choices"]:
            if not ch.startswith("#"):
                lint_tex("$" + ch + "$", p["id"] + " choice")


def esc(s):
    return html.escape(s, quote=False)


def choice_html(ch):
    return esc(ch[1:]) if ch.startswith("#") else "$" + esc(ch) + "$"


def tier_badge(t):
    name, pos = TIERS[t]
    bars = "".join(f'<i class="{"on" if k <= t else ""}"></i>' for k in (1, 2, 3))
    return (f'<span class="tier" title="Tier {t} of 3: {name}, about AMC 10 problem {pos[2:]}">'
            f'<span class="bars" aria-hidden="true">{bars}</span>'
            f'<span class="tier-name">Tier {t} · {name}</span>'
            f'<span class="tier-pos">{pos}</span></span>')


def build_page(letters):
    by_cat = {}
    for p in PROBLEMS:
        by_cat.setdefault(p["cat"], []).append(p)
    domain_name = dict(DOMAINS)

    sections, nav = [], []
    for dkey, dname in DOMAINS:
        cats = [c for c in CATEGORIES if c["domain"] == dkey]
        nav.append(f'<li class="nav-domain" data-domain="{dkey}"><span>{esc(dname)}</span><ol>')
        for c in cats:
            cid = c["code"].lower()
            dots = "".join(f'<i class="dot" data-for="{p["id"]}"></i>' for p in by_cat[c["code"]])
            nav.append(f'<li><a href="#{cid}"><span class="code">{c["code"]}</span>'
                       f'<span class="nav-name">{esc(c["name"])}</span>'
                       f'<span class="dots" aria-hidden="true">{dots}</span></a></li>')
            cards = []
            for p in sorted(by_cat[c["code"]], key=lambda p: p["tier"]):
                pid = p["id"]
                buttons = "".join(
                    f'<button type="button" class="choice" data-letter="{L}" aria-pressed="false">'
                    f'<span class="bubble" aria-hidden="true">{L}</span>'
                    f'<span class="sr">Choice {L}: </span><span class="choice-tex">{choice_html(ch)}</span></button>'
                    for L, ch in zip("ABCDE", p["choices"]))
                ans_letter = letters[pid]
                ans_choice = p["choices"]["ABCDE".index(ans_letter)]
                cards.append(f"""
<article class="card" id="p-{pid.replace('.', '-').lower()}" data-id="{pid}" data-tier="{p['tier']}" data-answer="{ans_letter}">
  <header class="card-head"><span class="pid">{pid}</span>{tier_badge(p['tier'])}</header>
  <p class="stmt">{esc(p['q'])}</p>
  <div class="choices{' wide' if is_wide(p['choices']) else ''}" role="group" aria-label="Answer choices for {pid}">{buttons}</div>
  <footer class="card-foot">
    <p class="status" aria-live="polite"></p>
    <button type="button" class="reveal" aria-expanded="false" aria-controls="sol-{pid}">Show solution</button>
  </footer>
  <div class="solution" id="sol-{pid}" hidden>
    <p class="answer-line"><span class="bubble filled" aria-hidden="true">{ans_letter}</span>
      <span>Answer ({ans_letter}) <span class="answer-val">{choice_html(ans_choice)}</span></span></p>
    <p class="sol-text">{esc(p['sol'])}</p>
  </div>
</article>""")
            sections.append(f"""
<section class="cat" id="{cid}" data-domain="{dkey}">
  <header class="cat-head">
    <p class="cat-kicker"><span class="code">{c['code']}</span> {esc(domain_name[dkey])}</p>
    <h2>{esc(c['name'])}</h2>
    <p class="idea"><span class="idea-label">Key idea</span> {esc(c['idea'])}</p>
  </header>
  {''.join(cards)}
</section>""")
        nav.append("</ol></li>")

    jump = "".join(f'<option value="{c["code"].lower()}">{c["code"]} · {esc(c["name"])}</option>'
                   for c in CATEGORIES)
    chips = '<button type="button" class="chip" data-domain="all" aria-pressed="true">All</button>' + "".join(
        f'<button type="button" class="chip" data-domain="{k}" aria-pressed="false">{esc(n)}</button>'
        for k, n in DOMAINS)

    page = TEMPLATE
    for key, val in {
        "{{N_PROBLEMS}}": str(len(PROBLEMS)),
        "{{N_CATS}}": str(len(CATEGORIES)),
        "{{NAV}}": "".join(nav),
        "{{SECTIONS}}": "".join(sections),
        "{{JUMP}}": jump,
        "{{CHIPS}}": chips,
    }.items():
        page = page.replace(key, val)
    assert "{{" not in page
    return page


def md_math(s):
    # GitHub's Markdown eats the backslash in \{ and \}, so use the named forms
    # (GitHub also needs the closing $ to follow a non-space character)
    s = re.sub(r"\\\{", r"\\lbrace ", s)
    s = re.sub(r"\\\}(?=[A-Za-z])", r"\\rbrace ", s)
    return re.sub(r"\\\}", r"\\rbrace", s)


def md_choice(ch):
    return ch[1:] if ch.startswith("#") else f"${md_math(ch)}$"


def build_markdown(letters):
    by_cat = {}
    for p in PROBLEMS:
        by_cat.setdefault(p["cat"], []).append(p)
    probs = [f"# AMC 10 Technique Drills: Problems\n",
             f"{len(PROBLEMS)} problems in {len(CATEGORIES)} technique categories, three per category: "
             "Tier 1 ≈ AMC 10 problems 1–10, Tier 2 ≈ 11–18, Tier 3 ≈ 19–25 (estimates). "
             "Answers and worked solutions are in [solutions.md](solutions.md). "
             "Every answer is checked by computer in `build.py`.\n"]
    sols = [f"# AMC 10 Technique Drills: Answers & Solutions\n",
            "Problems are in [problems.md](problems.md). Every answer below was recomputed independently "
            "(brute force, exact arithmetic, coordinates, or numeric integration) by `build.py`.\n",
            "## Answer key\n", "| Category | Tier 1 | Tier 2 | Tier 3 |", "|---|:---:|:---:|:---:|"]
    for c in CATEGORIES:
        row = " | ".join(f"{p['id']} **{letters[p['id']]}**" for p in sorted(by_cat[c["code"]], key=lambda p: p["tier"]))
        sols.append(f"| {c['code']} {c['name']} | {row} |")
    sols.append("")
    for dkey, dname in DOMAINS:
        probs.append(f"## {dname}\n")
        sols.append(f"## {dname}\n")
        for c in [c for c in CATEGORIES if c["domain"] == dkey]:
            probs.append(f"### {c['code']} · {c['name']}\n")
            probs.append(f"*Key idea:* {md_math(c['idea'])}\n")
            sols.append(f"### {c['code']} · {c['name']}\n")
            for p in sorted(by_cat[c["code"]], key=lambda p: p["tier"]):
                name, pos = TIERS[p["tier"]]
                probs.append(f"**{p['id']}** · Tier {p['tier']} ({name}, {pos})\n")
                probs.append(md_math(p["q"]) + "\n")
                probs.append(" &emsp; ".join(f"**({L})** {md_choice(ch)}" for L, ch in zip("ABCDE", p["choices"])) + "\n")
                L = letters[p["id"]]
                sols.append(f"**{p['id']}** · Answer **({L})** {md_choice(p['choices']['ABCDE'.index(L)])}\n")
                sols.append(md_math(p["sol"]) + "\n")
    return "\n".join(probs), "\n".join(sols)


def write_outputs(letters, here, fragment_path=None):
    lint_all()
    page = build_page(letters)
    head = ('<!doctype html>\n<html lang="en">\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n')
    (here / "index.html").write_text(head + page + "\n</html>\n", encoding="utf-8")
    probs_md, sols_md = build_markdown(letters)
    (here / "problems.md").write_text(probs_md, encoding="utf-8")
    (here / "solutions.md").write_text(sols_md, encoding="utf-8")
    written = ["index.html", "problems.md", "solutions.md"]
    if fragment_path:
        Path(fragment_path).write_text(page, encoding="utf-8")
        written.append(str(fragment_path))
    print("Wrote " + ", ".join(written))


TEMPLATE = (Path(__file__).resolve().parent / "page_template.html").read_text(encoding="utf-8")
