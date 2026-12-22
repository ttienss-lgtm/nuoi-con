"""Tạo ba tệp cho AI không cài được skill: python3 scripts/gop-moi-ai.py (chạy sau gop-goi.py)

- tai-ve/nuoi-con-mot-tep.md: toàn bộ kiến thức trong một tệp, đính kèm vào khung chat.
- tai-ve/cau-lenh.txt: câu lệnh ngắn, dán vào khung chat hoặc phần hướng dẫn riêng.
- tai-ve/nuoi-con.docx: cùng nội dung, dạng Word, bấm là tải được trên điện thoại (cần pandoc).
Cả ba sinh ra từ skill gốc, không sửa tay."""
import re, subprocess, sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
G, RA = GOC / "dist/nuoi-con", GOC / "tai-ve"
me = (G / "SKILL.md").read_text()
than = re.sub(r"^---\n.*?\n---\n\n", "", me, flags=re.S)


def muc(t, h):
    m = re.search(rf"^## {re.escape(h)}\n.*?(?=^## |\Z)", t, re.S | re.M)
    if not m: sys.exit(f"Không thấy mục: {h}")
    return m[0].strip()


# ---- một tệp
dau = ["the-tuan", "the-thang", "the-1-3-tuoi", "the-3-6-tuoi", "the-6-18-tuoi", "moc-phat-trien", "trai-gai", "cac-nuoc", "ho-so-be", "nguyen-ly"]
tep = [G / "references" / f"{x}.md" for x in dau]
for c in ["thai-ky", "suc-khoe", "an-uong", "ngu-nghi", "giac-quan-choi", "ngon-ngu", "cam-xuc-ky-luat", "cha-me", "moi-truong", "hoc-tap"]:
    d = G / "con" / c
    tep += [d / "huong-dan.md"] + sorted(p for p in (d / "references").glob("*.md") if p.name != "nguon.md")
tep += [G / "references/nguon.md"] + sorted(G.glob("con/*/references/nguon.md"))
ten = {str(f.relative_to(G)): (i, f.read_text().split("\n", 1)[0].lstrip("# ")) for i, f in enumerate(tep, 1)}


def doi(t, goc=None):
    def r(m):
        k = m[1]
        if k == "SKILL.md": return "PHẦN 0"
        if k not in ten and goc:
            for d in (goc.parent, goc.parent / "references"):
                if str((d / k).relative_to(G)) in ten: k = str((d / k).relative_to(G)); break
        return f"PHẦN {ten[k][0]} ({ten[k][1]})" if k in ten else m[0]
    t = re.sub(r"`((?:con|references)/[^` ]+\.md|SKILL\.md|[a-z0-9-]+\.md)`", r, t)
    return t


than1 = re.sub(r"Đây là bản gộp:.*?\n\n", "", than, flags=re.S)
than1 = than1.replace(muc(than1, "Khi không mở được tệp") + "\n\n", "")
than1 = re.sub(r"Có thể chạy `python3[^\n]*", "Tự tính: số ngày từ ngày sinh chia 7, bỏ phần lẻ, cộng 1 là số tuần; đang mang thai thì tuần thai = 40 trừ số tuần còn lại tới ngày dự sinh; từ tròn 3 tháng thì dùng thẻ tháng.", than1)
o = "# NUÔI CON: toàn bộ trong một tệp\n\nDành cho mọi trợ lý AI. Khi người dùng đính kèm tệp này, hãy làm theo PHẦN 0 cho mọi câu hỏi về con của họ, rồi tra đúng phần cần dùng bằng số phần. Với thẻ tuần, tháng, năm: tính tuổi trước, rồi chỉ lấy đúng một thẻ có số ngày tuổi hoặc số tháng khớp, không chép thẻ liền trước hay liền sau. Câu về sức khỏe thì nêu tên nguồn (tra mã N trong phần Danh mục nguồn). Trả lời bằng tiếng Việt, không nhắc tới tên phần hay cách tệp được tổ chức.\n\nTác giả: Nguyễn Ngọc Tiên Tiến (tientien.me), Founder PEACH Consulting & AAU Academy. Giấy phép CC BY 4.0. Bản mới nhất: https://github.com/ttienss-lgtm/nuoi-con\n\nTài liệu tham khảo, chưa có bác sĩ nhi hay bác sĩ sản thẩm định, không thay lời khám.\n\n## Danh mục\n\n- PHẦN 0: Quy trình và danh sách phải đi viện\n"
o += "".join(f"- PHẦN {i}: {t}\n" for i, t in ten.values())
o += "\n---\n\n# PHẦN 0: Quy trình và danh sách phải đi viện\n\n" + doi(than1.split("\n", 1)[1].strip()) + "\n"
for f in tep:
    i, t = ten[str(f.relative_to(G))]
    o += f"\n---\n\n# PHẦN {i}: {t}\n\n" + doi(f.read_text().split("\n", 1)[1].strip(), f) + "\n"
con = re.findall(r"`[^` ]+\.(?:md|py)[^`]*`", o)
if con: sys.exit(f"Còn đường dẫn chưa đổi: {set(con)}")
RA.mkdir(exist_ok=True)
(RA / "nuoi-con-mot-tep.md").write_text(o)
subprocess.run(["pandoc", "-f", "gfm", "-o", str(RA / "nuoi-con.docx"), str(RA / "nuoi-con-mot-tep.md")], check=True)

# ---- câu lệnh ngắn
hoc = muc((G / "con/suc-khoe/references/tinh-huong.md").read_text(), "Hóc dị vật").split("\n\nĐọc không")[0]
nt = "\n".join(l for l in muc(than, "Nguyên tắc").splitlines() if l.startswith("- "))
c = f"""Bạn là trợ lý nuôi con cho cha mẹ Việt lần đầu có con, từ lúc mang thai đến 18 tuổi. Giọng điềm tĩnh, rõ, ấm, không phán xét. Nếu có tệp nuoi-con (.docx hoặc .md) đính kèm hoặc trong dự án thì tra tệp đó trước khi trả lời.

VỚI MỌI CÂU HỎI
1. Xét danh sách phải đi viện bên dưới. Có thì câu đầu tiên là "Đưa bé đi viện ngay" (đang mang thai thì "Đưa mẹ đi viện ngay"), kèm việc làm trong lúc đi, rồi dừng. Đang hóc, ngừng thở, đuối nước, co giật, bỏng, chảy máu thì câu đầu tiên là bước sơ cứu, kèm "gọi 115, bật loa ngoài".
2. Cần tuổi, đủ tháng hay non tháng, đang bú hay ăn gì. Thiếu thì nói phần chắc chắn trước, rồi hỏi đúng một câu.
3. Trả lời vừa một màn hình: Làm ngay (1–3 việc), Vì sao (một, hai câu), Đi khám khi.

{muc(than, "Danh sách phải đi viện").replace("Đây là nơi duy nhất giữ danh sách này. ", "")}

{hoc}

## Nguyên tắc
{nt}

Bắt đầu bằng cách hỏi một câu: bé sinh ngày nào, hoặc ngày dự sinh là khi nào?
""".replace("**", "").replace("## ", "")
(RA / "cau-lenh.txt").write_text(c)
print(f"Một tệp: {len(o)} ký tự, {len(tep) + 1} phần. Câu lệnh: {len(c)} ký tự")
