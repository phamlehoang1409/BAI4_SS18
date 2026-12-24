import os
import subprocess
import sys

from len_may_bay import board_passengers, check_in, make_passengers, sort_passengers


def check_sort_and_copy():
    passengers = make_passengers()
    original = [[p[0], p[1], p[2]] for p in passengers]
    ordered = sort_passengers(passengers)
    assert passengers == original
    assert [p[0] for p in ordered] == ["VJ1004", "VJ1002", "VJ1006", "VJ1005", "VJ1003", "VJ1001"]
    ordered[0][2] = "40F"
    assert passengers[3][2] == "18B"
    print("Đạt mục 1: Xếp đúng 3 tiêu chí và không sửa danh sách gốc")


def check_in_validation():
    passengers = make_passengers()

    ok, msg = check_in(passengers, " vj1007 ", " thường ", " 25d ")
    assert ok and msg == "Đã check-in VJ1007"
    assert passengers[-1] == ["VJ1007", "Thường", "25D"]

    ok, msg = check_in(passengers, "VJ1008", "Thường", "31f")
    assert not ok and msg == "Ghế 31F đã có người"

    ok, msg = check_in(passengers, "vj1001", "Thường", "10A")
    assert not ok and msg == "Hành khách đã check-in: VJ1001"

    ok, msg = check_in(passengers, "VJ1009", "VIP", "3A")
    assert not ok and msg == "Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường"

    for bad_ticket in ("AB1234", "VJ123", "VJ12345", "VJ12A4", ""):
        ok, msg = check_in(passengers, bad_ticket, "Thường", "10A")
        assert not ok and msg == "Mã vé phải có dạng VJ và 4 chữ số"

    for bad_seat in ("0A", "41A", "12G", "12", "A12", ""):
        ok, msg = check_in(passengers, "VJ1010", "Thường", bad_seat)
        assert not ok and msg == "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F"

    assert len(passengers) == 7
    print("Đạt mục 2: Check-in chuẩn hóa và chặn đủ dữ liệu sai")


def check_boarding():
    passengers = make_passengers()
    for bad_k in ("0", "7", "-1", "2.5", "abc", "", 0, 7, True):
        ok, invited, msg = board_passengers(passengers, bad_k)
        assert not ok and invited == [] and msg == "Số khách phải từ 1 đến 6"

    ok, invited, msg = board_passengers(passengers, "2")
    assert ok and invited == ["VJ1004", "VJ1002"]
    assert msg == "Mời lên máy bay: VJ1004, VJ1002"
    assert len(passengers) == 4

    ok, invited, msg = board_passengers(passengers, "4")
    assert ok and invited == ["VJ1006", "VJ1005", "VJ1003", "VJ1001"]
    assert passengers == []

    ok, invited, msg = board_passengers(passengers, "1")
    assert not ok and invited == [] and msg == "Không còn khách chờ"
    print("Đạt mục 3: Mời khách lên máy bay và xử lý danh sách trống")


def check_cli():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    main_path = os.path.join(base_dir, "main.py")
    script_input = "\n".join([
        "1",
        "2", "vj1007", "thường", "25d",
        "2", "VJ1008", "Thường", "31f",
        "2", "VJ1009", "VIP", "3A",
        "2", "AB12", "Thường", "3A",
        "2", "VJ1001", "Thường", "3A",
        "2", "VJ1010", "Thường", "41A",
        "3", "0",
        "3", "10",
        "3", "abc",
        "3", "2",
        "3", "5",
        "1",
        "9",
        "4",
        "",
    ])
    env = dict(os.environ)
    env["PYTHONIOENCODING"] = "utf-8"
    result = subprocess.run(
        [sys.executable, main_path],
        input=script_input,
        text=True,
        encoding="utf-8",
        capture_output=True,
        env=env,
        timeout=10,
    )
    assert result.returncode == 0
    out = result.stdout
    expected_texts = [
        "1. VJ1004 | Hỗ trợ đặc biệt | ghế 18B",
        "2. VJ1002 | SkyBoss | ghế 2A",
        "3. VJ1006 | SkyBoss | ghế 1C",
        "4. VJ1005 | Thường | ghế 31A",
        "5. VJ1003 | Thường | ghế 31F",
        "6. VJ1001 | Thường | ghế 12C",
        "Đã check-in VJ1007",
        "Lỗi: Ghế 31F đã có người",
        "Lỗi: Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường",
        "Lỗi: Mã vé phải có dạng VJ và 4 chữ số",
        "Lỗi: Hành khách đã check-in: VJ1001",
        "Lỗi: Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F",
        "Lỗi: Số khách phải từ 1 đến 7",
        "Mời lên máy bay: VJ1004, VJ1002",
        "Mời lên máy bay: VJ1006, VJ1005, VJ1003, VJ1007, VJ1001",
        "Không còn khách chờ",
    ]
    for text in expected_texts:
        assert text in out, f"Thiếu: {text}"
    print("Đạt mục 4: Chạy thử giao diện main.py")


if __name__ == "__main__":
    check_sort_and_copy()
    check_in_validation()
    check_boarding()
    check_cli()
    print("Hoàn thành cả 4 mục kiểm tra")
