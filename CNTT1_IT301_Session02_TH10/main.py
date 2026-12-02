"""Chương trình menu dòng lệnh bảng xếp hạng Liên Quân. Chạy: python main.py"""
from xep_hang import make_players, top_fast, rank_fast, find_player, apply_match, benchmark

SIZES = (500, 1000, 2000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GARENA LIÊN QUÂN - BẢNG XẾP HẠNG MÙA 30 =====")
    print("1. Xem top k")
    print("2. Cập nhật điểm sau trận")
    print("3. Tra cứu hạng")
    print("4. Đo so sánh bản cũ và bản mới")
    print("5. Thoát")


def top_menu(players):
    """Chức năng 1: hỏi k (số nguyên dương), in top k "<hạng>. <tên> - <điểm> điểm"."""
    if len(players)==0:
        raise ValueError("Bang xep hang trong")
    try:
        k = int(input("Nhap vao top k: "))
        if k<0:
            print("Nhap vao so nguyen duong k2")
        elif k>=0:
            lst = top_fast(players,k)
            for i in range(len(lst)):
                print(f"{i+1}. {lst[i][0]} - {lst[i][1]} điểm")
    except ValueError:
        print("Nhap vao so nguyen duong k")


def match_menu(players):
    """Chức năng 2: hỏi tên và điểm trận; in điểm mới và hạng mới, hoặc "Lỗi: <thông báo>"."""
    name = input("Nhap ten: ").strip().lower()
    score = input("Nhap diem: ").strip()
    try:
        result = apply_match(players,name,score)
        print(result)
    except ValueError as a:
        print(f"Lỗi: {a}")

def search_ranking(players):
    if len(players)==0:
        raise ValueError("Bang xep hang trong")
    name = input("Nhap ten: ").strip().lower()
    try:
        information = rank_fast(players,name)
        if information is None:
            print(f"Khong tim thay thong tin nguoi choi ten {name}")
        print(f"hang hien tai: {information}")
    except ValueError as a:
        print("Loi: {a}")
    

def benchmark_menu():
    """Chức năng 4: in bảng thời gian tra hạng của bản cũ và bản mới với n = 500, 1.000, 2.000."""
    rows = benchmark([500, 1000, 2000, 200000])
    print(f"{'n':>8} | {'Bản cũ (ms)':>15} | {'Bản mới (ms)':>15}")
    print("-" * 44)
    for n, ms_slow, ms_fast in rows:
        n_str = f"{n:,}".replace(",", ".")
        print(f"{n_str:>8} | {ms_slow:>15.4f} | {ms_fast:>15.4f}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    while True:
        show_menu()
        choice = str(input("Choice: ")).strip()
        if not (choice.isdigit()):
            print("Can phai chon so nguyen tu 1 den 5")
        decision = int(choice)
        match decision:
            case 1:
                top_menu(make_players())
            case 2:
                match_menu(make_players())
            case 3:
                search_ranking(make_players())
            case 4:
                benchmark_menu()
            case 5:
                print("Thanks for using")
                break
            case _:
                print("Can phai chon so nguyen tu 1 den 5")


if __name__ == "__main__":
    main()
