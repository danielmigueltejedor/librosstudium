#!/usr/bin/env python3
"""Normalize numeric decimal points to Spanish decimal commas across Studium LaTeX books.

Rules:
- In LaTeX math mode: `3.14` -> `3{,}14` (avoids thin space after math comma).
- In prose: `3.14` -> `3,14`, skipping section/figure/regulation/version numbers.
- Never modifies comments, TikZ/pgfplots, verbatim/lstlisting, URLs, labels,
  citations, paths, file names, TeX dimensions (`0.5\\linewidth`, `1.2pt`),
  or command optional arguments `[...]`.
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

SKIP_ENVS = {
    "tikzpicture",
    "axis",
    "lstlisting",
    "verbatim",
    "Verbatim",
    "minted",
    "filecontents",
    "filecontents*",
}

MATH_ENVS = {
    "equation",
    "equation*",
    "align",
    "align*",
    "alignat",
    "alignat*",
    "gather",
    "gather*",
    "multline",
    "multline*",
    "eqnarray",
    "eqnarray*",
    "flalign",
    "flalign*",
}

# Commands whose braced argument(s) must never be altered
SKIP_CMD_1 = {
    "label", "ref", "eqref", "pageref", "autoref", "nameref",
    "cite", "citep", "citet", "nocite", "bibitem",
    "input", "include", "includegraphics", "lstinputlisting", "graphicspath",
    "url", "path", "texttt", "verb", "definecolor", "colorlet",
    "usepackage", "documentclass", "bibliographystyle", "bibliography",
    "studiumcaption",  # only first arg is label; handled specially below
    "hyperref", "href", "hspace", "hspace*", "vspace", "vspace*",
    "setlength", "addtolength", "fontsize", "rule", "resizebox", "scalebox",
    "needspace", "Needspace",
}

TEX_UNITS = r"(?:pt|bp|pc|dd|cc|sp|in|cm|mm|em|ex|mu|\\)"

# Prose prefixes indicating an identifier, section, or regulation number rather than a decimal
PROSE_SKIP_PREFIX = re.compile(
    r"(?:"
    r"\b(?:[Tt]ema|[Ss]ecci[oó]n|[Cc]ap[ií]tulo|[Aa]partado|[Bb]loque|[Pp]arte|"
    r"[Ff]igura|[Ff]ig\.|[Cc]uadro|[Tt]abla|[Ee]cuaci[oó]n|[Ee]c\.|"
    r"[Pp]unto|[Aa]nexo|[Aa]rt[ií]culo|[Rr]egla|[Pp]r[aá]ctica|"
    r"[Ss]imulacro|[Ee]jercicio|[Pp]roblema|[Cc]aso|[Vv]ersi[oó]n|"
    r"CS|CS-E|CS-25|CS-23|AMC|GM|OACI|ICAO|EASA|FAA|FAR|JAR|EMAR|PERAM|"
    r"ISO|ASTM|SAE|NACA|NASA|MIL|ATA|MSG|IEC|IEEE|ANSI|EN|UNE|"
    r"Part|Parte|Subpart|Subparte|S|P|M|C|T|E|A|B|D|F|R|v|V)"
    r"[\s\-~]*$"
    r")",
    re.UNICODE,
)

NUM_DOT_RE = re.compile(r"(?<![A-Za-z0-9_.])(\d+)\.(\d+)(?![A-Za-z0-9_.])")


def _match_braces(text: str, pos: int) -> int:
    """Given text[pos] == '{', return index right after matching '}'."""
    depth = 0
    i = pos
    n = len(text)
    while i < n:
        ch = text[i]
        if ch == "\\" and i + 1 < n:
            i += 2
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    return n


def _match_brackets(text: str, pos: int) -> int:
    """Given text[pos] == '[', return index right after matching ']'."""
    depth = 0
    i = pos
    n = len(text)
    while i < n:
        ch = text[i]
        if ch == "\\" and i + 1 < n:
            i += 2
            continue
        if ch == "[":
            depth += 1
        elif ch == "]":
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    return n


def _replace_decimals_in_segment(seg: str, in_math: bool) -> str:
    def repl(m: re.Match[str]) -> str:
        start, end = m.start(), m.end()
        tail = seg[end:]
        # Skip TeX dimensions like 0.5\linewidth, 1.2pt, 2.5cm
        if re.match(r"\s*" + TEX_UNITS, tail):
            # In math mode, `0.5\times` or `0.5\,` or `0.5\mathrm` SHOULD be converted!
            if in_math and re.match(r"\\(?:,|;|!| |quad|qquad|times|cdot|mathrm|text|SIu|circ|%|mathrm|operatorname|left|right|frac|sqrt|sin|cos|tan|ln|log|exp|pi|Raire|gzero|end|item|approx|simeq|le|leq|ge|geq|pm|mp|to|rightarrow|implies|iff)\b|\\[,;!% ]", tail):
                pass
            elif re.match(r"\s*(?:pt|bp|pc|dd|cc|sp|in|cm|mm|em|ex|mu)\b", tail):
                # In prose or math, `1.5 mm` with a space is a physical measurement!
                # Only skip when immediately attached (no space) like `1.5mm` in TeX dimen,
                # OR inside math/prose? Wait: in LaTeX text, `1.5mm` can be a physical length
                # or a TeX dimen. We already skip `\hspace{...}`, `[...]`, `\rule`, `p{...}`!
                # Still be conservative: if attached directly to pt|bp|pc|em|ex|sp|dd|cc|in, skip!
                if re.match(r"(?:pt|bp|pc|dd|cc|sp|em|ex|cm|mm|in)\b", tail):
                    return m.group(0)
            elif re.match(r"\\(?:linewidth|textwidth|textheight|paperwidth|paperheight|baselineskip|columnsep|tabcolsep|parindent|parskip)\b", tail):
                return m.group(0)
        # Skip followed by `.` (like 1.2.3) or `.-` (like 1.2.-) or `)` in numbered list
        if tail.startswith(".-") or tail.startswith("."):
            return m.group(0)
        if not in_math:
            prefix = seg[max(0, start - 32):start]
            if PROSE_SKIP_PREFIX.search(prefix):
                return m.group(0)
            # Skip table column specs like p{.15\linewidth} (leading dot wouldn't match \d+\.\d+ anyway)
            # Skip dates like 18.08.2026 (already excluded by trailing dot)
            # Skip `S1.2`, `P1.2` already excluded by lookbehind (?<![A-Za-z0-9_.])
            # Skip section/item numbering at line start like `1.1 ` or `2.3 `
            line_start = seg.rfind("\n", 0, start) + 1
            before_on_line = seg[line_start:start]
            if before_on_line.strip() == "" and re.match(r"\s+[A-ZÁÉÍÓÚÑ]", tail):
                return m.group(0)
            return f"{m.group(1)},{m.group(2)}"
        else:
            # In math mode, skip S1.2 (already excluded by lookbehind), skip TeX length macros
            return f"{m.group(1)}{{,}}{m.group(2)}"

    return NUM_DOT_RE.sub(repl, seg)


def normalize_tex(text: str) -> str:
    """Walk LaTeX source preserving environments, commands, comments, and math/prose boundaries."""
    out: list[str] = []
    n = len(text)
    i = 0
    in_math = False
    math_delim = ""  # "$", "$$", "\\)", "\\]", or env name

    # Track verbatim/preamble: do not touch before \begin{document}
    doc_start = text.find(r"\begin{document}")
    if doc_start != -1:
        out.append(text[:doc_start])
        i = doc_start

    buf: list[str] = []

    def flush():
        if buf:
            seg = "".join(buf)
            buf.clear()
            out.append(_replace_decimals_in_segment(seg, in_math))

    while i < n:
        ch = text[i]

        # 1. Comment to end of line
        if ch == "%":
            flush()
            nl = text.find("\n", i)
            end = n if nl == -1 else nl + 1
            out.append(text[i:end])
            i = end
            continue

        # 2. Escaped character or command
        if ch == "\\":
            # Math delimiters \( \) \[ \]
            if not in_math and text.startswith(r"\(", i):
                flush()
                out.append(r"\(")
                in_math = True
                math_delim = r"\)"
                i += 2
                continue
            if in_math and math_delim == r"\)" and text.startswith(r"\)", i):
                flush()
                out.append(r"\)")
                in_math = False
                math_delim = ""
                i += 2
                continue
            if not in_math and text.startswith(r"\[", i):
                flush()
                out.append(r"\[")
                in_math = True
                math_delim = r"\]"
                i += 2
                continue
            if in_math and math_delim == r"\]" and text.startswith(r"\]", i):
                flush()
                out.append(r"\]")
                in_math = False
                math_delim = ""
                i += 2
                continue

            # Parse control sequence name
            m_cmd = re.match(r"\\([A-Za-z@]+\*?)", text[i:])
            if m_cmd:
                cmd = m_cmd.group(1)
                cmd_end = i + len(m_cmd.group(0))

                # \begin{env}
                if cmd == "begin" and cmd_end < n and text[cmd_end] == "{":
                    env_end = _match_braces(text, cmd_end)
                    env = text[cmd_end + 1:env_end - 1]
                    if env in SKIP_ENVS:
                        flush()
                        end_tok = rf"\end{{{env}}}"
                        pos_end = text.find(end_tok, env_end)
                        stop = n if pos_end == -1 else pos_end + len(end_tok)
                        out.append(text[i:stop])
                        i = stop
                        continue
                    if env in MATH_ENVS and not in_math:
                        flush()
                        out.append(text[i:env_end])
                        in_math = True
                        math_delim = env
                        i = env_end
                        continue
                    # For non-math envs like tabular/longtable/tcolorbox/minipage, skip their [...] and colspec {...}
                    flush()
                    cur = env_end
                    while cur < n and text[cur] == "[":
                        cur = _match_brackets(text, cur)
                    if env in {"tabular", "longtable", "array", "minipage", "studiumworked"} and cur < n and text[cur] == "{":
                        arg_end = _match_braces(text, cur)
                        if env == "studiumworked":
                            # Normalize title of studiumworked box as prose
                            out.append(text[i:cur + 1])
                            out.append(_replace_decimals_in_segment(text[cur + 1:arg_end - 1], False))
                            out.append("}")
                        else:
                            out.append(text[i:arg_end])
                        i = arg_end
                        continue
                    out.append(text[i:cur])
                    i = cur
                    continue

                # \end{env}
                if cmd == "end" and cmd_end < n and text[cmd_end] == "{":
                    env_end = _match_braces(text, cmd_end)
                    env = text[cmd_end + 1:env_end - 1]
                    if in_math and math_delim == env:
                        flush()
                        out.append(text[i:env_end])
                        in_math = False
                        math_delim = ""
                        i = env_end
                        continue

                # \verb|...|
                if cmd == "verb" and cmd_end < n:
                    flush()
                    delim = text[cmd_end]
                    end_v = text.find(delim, cmd_end + 1)
                    stop = n if end_v == -1 else end_v + 1
                    out.append(text[i:stop])
                    i = stop
                    continue

                # Commands whose arguments must stay untouched
                if cmd in SKIP_CMD_1:
                    flush()
                    cur = cmd_end
                    while cur < n and text[cur] == "[":
                        cur = _match_brackets(text, cur)
                    if cur < n and text[cur] == "{":
                        cur = _match_braces(text, cur)
                        if cmd in {"rule", "resizebox", "fontsize"} and cur < n and text[cur] == "{":
                            cur = _match_braces(text, cur)
                    out.append(text[i:cur])
                    i = cur
                    continue

                # Any other command: keep command name & optional [...] untouched
                if cmd_end < n and text[cmd_end] == "[" and not in_math:
                    flush()
                    cur = _match_brackets(text, cmd_end)
                    out.append(text[i:cur])
                    i = cur
                    continue

                buf.append(text[i:cmd_end])
                i = cmd_end
                continue
            else:
                # Two-char escape like \%, \$, \{, \,
                buf.append(text[i:i + 2])
                i += 2
                continue

        # 3. $ and $$ math delimiters
        if ch == "$":
            if text.startswith("$$", i):
                flush()
                out.append("$$")
                if not in_math:
                    in_math = True
                    math_delim = "$$"
                elif math_delim == "$$":
                    in_math = False
                    math_delim = ""
                i += 2
                continue
            else:
                flush()
                out.append("$")
                if not in_math:
                    in_math = True
                    math_delim = "$"
                elif math_delim == "$":
                    in_math = False
                    math_delim = ""
                i += 1
                continue

        buf.append(ch)
        i += 1

    flush()
    return "".join(out)


def target_files() -> list[Path]:
    files = []
    for p in sorted((ROOT / "books").rglob("*.tex")):
        rel = p.relative_to(ROOT)
        parts = rel.parts
        if any(x in parts for x in ("figures-originales", "build", "work")):
            continue
        if p.name in ("preamble.tex", "editorial-config.tex", "bibliography.tex", "bibliografia.tex"):
            continue
        files.append(p)
    return files


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="Write normalized files")
    parser.add_argument("--book", help="Restrict to one book slug")
    args = parser.parse_args()

    changed_files = 0
    total_changes = 0
    for p in target_files():
        if args.book and p.relative_to(ROOT / "books").parts[0] != args.book:
            continue
        orig = p.read_text(encoding="utf-8")
        new = normalize_tex(orig)
        if new != orig:
            changed_files += 1
            diffs = sum(1 for a, b in zip(orig.splitlines(), new.splitlines()) if a != b)
            total_changes += diffs
            if args.apply:
                p.write_text(new, encoding="utf-8")
            print(f"{'UPDATED' if args.apply else 'WOULD UPDATE'} {p.relative_to(ROOT)} ({diffs} lines)")
    print(f"Total: {changed_files} files, {total_changes} lines")


if __name__ == "__main__":
    main()
