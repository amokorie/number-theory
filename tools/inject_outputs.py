"""Inject script outputs into lecture markdown: replaces the ```text block after each <!-- output: KEY --> marker."""
import re, sys, pathlib
md, outdir = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
s = md.read_text()
def rep(m):
    key = m.group(1)
    txt = (outdir / f"{key}.txt").read_text().rstrip("\n")
    return f"<!-- output: {key} -->\n```text\n{txt}\n```"
s2, n = re.subn(r"<!-- output: ([\w-]+) -->\n```text\n.*?```", rep, s, flags=re.S)
md.write_text(s2); print(f"injected {n} outputs into {md}")
