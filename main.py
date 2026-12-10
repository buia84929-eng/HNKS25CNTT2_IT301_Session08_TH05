"""Chương trình menu dòng lệnh bảng thông báo Tiki. Chạy: python main.py"""
from thong_bao import make_feed, push, latest, notice_at, bench_front, bench_index

FRONT_SIZES = (10000, 20000, 40000)
INDEX_SIZES = (2000, 4000, 8000)

def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TIKI - THÔNG BÁO ĐƠN HÀNG =====")
    print("1. Xem các thông báo mới nhất")
    print("2. Thêm thông báo")
    print("3. Xem thông báo theo thứ tự")
    print("4. Đo so sánh với list")
    print("5. Thoát")

def show_benchmark():
    print("\n===== ĐO SO SÁNH =====")
    print("1. Thêm vào đầu")
    print("2. Đọc theo vị trí")

    choice = input("Chọn phép đo (1-2): ").strip()

    if choice == "1":
        rows = bench_front(FRONT_SIZES)
    elif choice == "2":
        rows = bench_index(INDEX_SIZES)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    print("n | list (ms) | danh sách liên kết (ms)")

    for n, list_ms, linked_ms in rows:
        print(f"{n} | {list_ms:.4f} | {linked_ms:.4f}")

def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    feed = make_feed()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            if choice == "1":
                k = input("Số thông báo: ")
                notices = latest(feed, k)

                if not notices:
                    print("Bảng thông báo đang trống.")
                else:
                    for i, text in enumerate(notices, 1):
                        print(f"{i}. {text}")

            elif choice == "2":
                text = input("Nội dung: ")
                push(feed, text)
                print(f"Đã thêm. Có {feed.size} thông báo.")

            elif choice == "3":
                i = input("Thứ tự: ")
                print(notice_at(feed, i))

            elif choice == "4":
                show_benchmark()

            elif choice == "5":
                print("Cảm ơn bạn đã mua sắm trên Tiki!")
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        except ValueError as error:
            print(f"Lỗi: {error}")

if __name__ == "__main__":
    main()