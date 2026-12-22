"""Gộp 11 skill thành một skill duy nhất để tặng: python3 scripts/gop-goi.py [thư-mục-ra]

Skill con nằm ở con/<tên>/huong-dan.md, mọi đường dẫn tính từ gốc gói."""
import re, shutil, sys, zipfile
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
RA = Path(sys.argv[1]) if len(sys.argv) > 1 else GOC / "dist"
G = RA / "nuoi-con"
shutil.rmtree(G, ignore_errors=True)


def chung(t):
    t = re.sub(r"`nuoi-con-([a-z-]+)`, tệp `([a-z-]+\.md)`", r"`con/\1/references/\2`", t)
    return re.sub(r"`nuoi-con-([a-z-]+)`", r"`con/\1/huong-dan.md`", t)


def ghi(p, t):
    p.parent.mkdir(parents=True, exist_ok=True); p.write_text(t)


for sk in sorted((GOC / "skills").iterdir()):
    con = sk.name.removeprefix("nuoi-con").lstrip("-")
    for f in sk.rglob("*"):
        r = f.relative_to(sk)
        if f.is_dir() or r.parts[0] == "evals" or "__pycache__" in r.parts or r.name == "cap-nhat.md": continue
        t = f.read_text()
        if f.suffix != ".md": ghi(G / r, t); continue
        if not con:
            t = chung(t).replace(" Người biên soạn muốn thêm nội dung: `references/cap-nhat.md`.", "")
            if r.name == "SKILL.md":
                t = t.replace("## Quy trình cho mọi câu hỏi", "Đây là bản gộp: mỗi \"skill con\" là một thư mục trong `con/`. Mọi đường dẫn tính từ thư mục gốc của skill này. Mở `huong-dan.md` của phần cần dùng rồi mở đúng tệp nó chỉ.\n\n## Quy trình cho mọi câu hỏi")
            ghi(G / r, t)
        else:
            t = t.replace("`references/", f"`con/{con}/references/").replace("`../nuoi-con/", "`")
            t = chung(t)
            if r.name == "SKILL.md": t = re.sub(r"^---\n.*?\n---\n\n", "", t, flags=re.S); r = Path("huong-dan.md")
            ghi(G / "con" / con / r, t)
hong = [f"{f.relative_to(G)}: {l}" for f in G.rglob("*.md") for l in re.findall(r"`((?:con|references|scripts)/[^` ]+|SKILL\.md)", f.read_text()) if not (G / l).exists()]
if hong: sys.exit("Link hỏng trong gói gộp:\n" + "\n".join(hong))
shutil.copy(GOC / "LICENSE", G / "LICENSE")
z = RA / "nuoi-con.skill"
with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as o:
    for f in sorted(G.rglob("*")):
        if f.is_file(): o.write(f, f.relative_to(RA))
(GOC / "tai-ve").mkdir(exist_ok=True); shutil.copy(z, GOC / "tai-ve/nuoi-con.zip")
print("Đã gộp:", z, sum(1 for f in G.rglob("*") if f.is_file()), "tệp")
