from len_may_bay import board_passengers, check_in, make_passengers, sort_passengers


def print_menu():
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")


def print_passengers(rows):
    if not rows:
        print("Không còn khách chờ")
        return
    for i, (ticket, group, seat) in enumerate(rows, start=1):
        print(f"{i}. {ticket} | {group} | ghế {seat}")


def main():
    passengers = make_passengers()
    while True:
        print_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
        except EOFError:
            break
        if choice == "1":
            print_passengers(sort_passengers(passengers))
        elif choice == "2":
            try:
                raw_ticket = input("Mã vé: ")
                raw_group = input("Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): ")
                raw_seat = input("Ghế: ")
            except EOFError:
                break
            ok, message = check_in(passengers, raw_ticket, raw_group, raw_seat)
            if ok:
                print(message)
            else:
                print(f"Lỗi: {message}")
        elif choice == "3":
            try:
                raw_k = input("Số khách cần mời: ")
            except EOFError:
                break
            ok, _, message = board_passengers(passengers, raw_k)
            if ok:
                print(message)
            else:
                print(f"Lỗi: {message}")
        elif choice == "4":
            print("Đã thoát chương trình")
            break
        else:
            print("Lỗi: Vui lòng chọn từ 1 đến 4")
        print()


if __name__ == "__main__":
    main()
