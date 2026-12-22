"""Tính tuổi và thẻ cần mở.

Dùng: python3 the-tuoi.py 2026-12-15 [--du-sinh 2027-01-10] [--hom-nay 2027-02-01]
Đang mang thai: python3 the-tuoi.py --thai-du-sinh 2027-06-01   hoặc   --kinh-cuoi 2026-08-25
"""
import argparse
from datetime import date, timedelta


def thang_tron(sinh, nay):
    n = (nay.year - sinh.year) * 12 + nay.month - sinh.month
    return n - (nay.day < sinh.day)


def the(sinh, nay):
    ngay, thang = (nay - sinh).days, thang_tron(sinh, nay)
    if ngay < 0:
        return "Chưa tới ngày dự sinh: theo dặn dò của bác sĩ sơ sinh"
    if thang < 3:
        return f"Tuần {min(ngay // 7 + 1, 12)} trong the-tuan.md"
    if thang < 12:
        return f"Tháng {thang + 1} trong the-thang.md"
    if thang < 36:
        d = thang // 3 * 3
        return f"{d}–{d + 3} tháng trong the-1-3-tuoi.md"
    if thang < 72:
        d = thang // 6 * 6 / 12
        return f"{d:g}–{d + 0.5:g} tuổi trong the-3-6-tuoi.md".replace(".", ",", 2).replace(",md", ".md")
    if thang < 216:
        d = thang // 24 * 2
        return f"{d}–{d + 2} tuổi trong the-6-18-tuoi.md"
    return "Đã đủ 18 tuổi, không còn thẻ"


def the_thai(ngay):
    t = ngay // 7
    if t < 4: return "Chuẩn bị có thai"
    for a, b in [(4, 8), (9, 13), (14, 17), (18, 22), (23, 27), (28, 31), (32, 35), (36, 38)]:
        if t <= b: return f"Tuần {a}–{b}"
    return "Tuần 39 trở đi"


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("ngay_sinh", type=date.fromisoformat, nargs="?")
    p.add_argument("--thai-du-sinh", type=date.fromisoformat)
    p.add_argument("--kinh-cuoi", type=date.fromisoformat)
    p.add_argument("--du-sinh", type=date.fromisoformat)
    p.add_argument("--hom-nay", type=date.fromisoformat, default=date.today())
    a = p.parse_args()
    if a.thai_du_sinh or a.kinh_cuoi:
        kc = a.kinh_cuoi or a.thai_du_sinh - timedelta(days=280)
        n = (a.hom_nay - kc).days
        if not 0 <= n <= 308: p.error("ngày không khớp một thai kỳ, xem lại")
        print(f"Tuổi thai: {n // 7} tuần {n % 7} ngày, dự sinh {kc + timedelta(days=280)}")
        print("Thẻ:", the_thai(n), "trong the-thai-ky.md")
        raise SystemExit
    if not a.ngay_sinh: p.error("cần ngày sinh, hoặc --thai-du-sinh, --kinh-cuoi")
    if a.hom_nay < a.ngay_sinh:
        p.error("ngày sinh nằm sau hôm nay")
    print(f"Tuổi thật: {thang_tron(a.ngay_sinh, a.hom_nay)} tháng tròn, {(a.hom_nay - a.ngay_sinh).days} ngày")
    moc = a.ngay_sinh
    # Chỉ hiệu chỉnh khi sinh sớm từ 3 tuần và chưa quá 2 tuổi.
    if a.du_sinh and (a.du_sinh - a.ngay_sinh).days > 21 and thang_tron(a.ngay_sinh, a.hom_nay) < 24:
        moc = a.du_sinh
        print("Sinh non: thẻ tính theo tuổi hiệu chỉnh, tiêm chủng theo tuổi thật")
    print("Thẻ:", the(moc, a.hom_nay))
