"""Kiểm bộ skill: python3 scripts/kiem.py [thư-mục-skill ...]. Thoát 1 nếu có lỗi."""
import re, sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
CU = ["đỉnh khoảng 6–8", "đỉnh quanh 6–8", "tre-nho.md", "so-sinh.md", "hoc-sinh.md", "an-toan.md", "sau-nuoc.md", "{", "Dưới 4 tháng không luyện"]
loi, so = [], 0
for sk in sorted((GOC / "skills").iterdir()):
    t = (sk / "SKILL.md").read_text()
    m = re.match(r'---\nname: (.+)\ndescription: "(.+)"\n---\n', t)
    if not m:
        loi.append(f"{sk.name}: sai phần đầu"); continue
    if m[1] != sk.name: loi.append(f"{sk.name}: tên không khớp thư mục")
    if len(m[2]) > 1024: loi.append(f"{sk.name}: mô tả dài {len(m[2])}")
    if len(t.splitlines()) > 500: loi.append(f"{sk.name}: SKILL.md quá 500 dòng")
    if not (sk / "evals/cau-thu.md").exists(): loi.append(f"{sk.name}: thiếu câu thử")
    for f in sk.rglob("*.md"):
        so += 1
        x = f.read_text(); ten = f.relative_to(GOC)
        if len(x.splitlines()) > 100 and "**Mục lục:**" not in x and f.name != "SKILL.md": loi.append(f"{ten}: thiếu mục lục")
        for c in CU:
            if c in x: loi.append(f"{ten}: còn chữ cũ '{c}'")
        for l in re.findall(r"`((?:\.\./|references/|scripts/)[^` ]+)", x):
            if f.name == "cap-nhat.md": continue
            if not (sk / l).exists(): loi.append(f"{ten}: link hỏng {l}")
        for l in re.findall(r"`(nuoi-con-[a-z-]+)`", x):
            if not (GOC / "skills" / l).is_dir(): loi.append(f"{ten}: không có skill {l}")
        n = None
        for i, d in enumerate(x.splitlines(), 1):
            if d.startswith("|"):
                c = d.count("|")
                if n and c != n: loi.append(f"{ten}:{i}: bảng lệch cột")
                n = c
            else: n = None
    if sk.name != "nuoi-con":
        me = (GOC / "skills/nuoi-con/SKILL.md").read_text()
        if f"`{sk.name}`" not in me: loi.append(f"{sk.name}: skill mẹ chưa dẫn tới")
the = "".join((GOC / f"skills/nuoi-con/references/{f}.md").read_text() for f in ["the-tuan", "the-thang", "the-1-3-tuoi", "the-3-6-tuoi", "the-6-18-tuoi"])
for d in ["Ba việc chính:**", "Việc của cha:**", "Trò chơi:**", "Đi khám khi:**"]:
    if the.count("- **" + d) != 41: loi.append(f"thẻ tuổi: '{d}' có {the.count('- **' + d)}, cần 41")
thai = (GOC / "skills/nuoi-con-thai-ky/references/the-thai-ky.md").read_text()
for d in ["Con lúc này:**", "Ba việc chính:**", "Việc của cha:**", "Gắn kết:**", "Đi khám khi:**"]:
    if thai.count("- **" + d) != 10: loi.append(f"thẻ thai kỳ: '{d}' có {thai.count('- **' + d)}, cần 10")
nguon = (GOC / "skills/nuoi-con/references/nguon.md").read_text()
if (GOC / "NGUON.md").read_text().split("\n", 1)[1] != nguon.split("\n", 1)[1]: loi.append("NGUON.md lệch với nguon.md của skill mẹ")
ma = set(re.findall(r"^\| (N\d+) \|", nguon, re.M))
for f in (GOC / "skills").rglob("*.md"):
    for c in set(re.findall(r"\bN\d{2,3}\b", f.read_text())) - ma: loi.append(f"{f.relative_to(GOC)}: mã nguồn {c} không có trong danh mục")
print("\n".join(loi) or f"Đạt: {so} tệp, 41 thẻ của bé, 10 thẻ thai kỳ, {len(ma)} nguồn, không lỗi")
sys.exit(bool(loi))
