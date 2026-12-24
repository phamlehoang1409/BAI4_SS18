GROUP_ORDER = {
    "Hỗ trợ đặc biệt": 0,
    "SkyBoss": 1,
    "Thường": 2,
}

GROUP_MAP = {
    "hỗ trợ đặc biệt": "Hỗ trợ đặc biệt",
    "skyboss": "SkyBoss",
    "thường": "Thường",
}

VALID_SEAT_LETTERS = "ABCDEF"


def make_passengers():
    return [
        ["VJ1001", "Thường", "12C"],
        ["VJ1002", "SkyBoss", "2A"],
        ["VJ1003", "Thường", "31F"],
        ["VJ1004", "Hỗ trợ đặc biệt", "18B"],
        ["VJ1005", "Thường", "31A"],
        ["VJ1006", "SkyBoss", "1C"],
    ]


def normalize_ticket(raw_ticket):
    if not isinstance(raw_ticket, str):
        return None
    code = raw_ticket.strip().upper()
    if len(code) == 6 and code.startswith("VJ") and code[2:].isascii() and code[2:].isdigit():
        return code
    return None


def normalize_group(raw_group):
    if not isinstance(raw_group, str):
        return None
    return GROUP_MAP.get(raw_group.strip().lower())


def parse_seat(raw_seat):
    if not isinstance(raw_seat, str):
        return None
    text = raw_seat.strip().upper()
    if len(text) < 2:
        return None
    letter = text[-1]
    row_text = text[:-1]
    if letter not in VALID_SEAT_LETTERS or not row_text.isascii() or not row_text.isdigit():
        return None
    row = int(row_text)
    if 1 <= row <= 40:
        return f"{row}{letter}"
    return None


def parse_k(raw_k, max_val):
    if isinstance(raw_k, bool):
        return None
    if isinstance(raw_k, int):
        value = raw_k
    elif isinstance(raw_k, str):
        text = raw_k.strip()
        if not text.isascii() or not text.isdigit():
            return None
        value = int(text)
    else:
        return None
    if 1 <= value <= max_val:
        return value
    return None


def boarding_key(passenger):
    seat = passenger[2]
    row = int(seat[:-1])
    letter = seat[-1]
    return GROUP_ORDER[passenger[1]], -row, letter


def sort_passengers(passengers):
    copied = [[p[0], p[1], p[2]] for p in passengers]
    for i in range(1, len(copied)):
        current = copied[i]
        current_key = boarding_key(current)
        j = i - 1
        while j >= 0 and boarding_key(copied[j]) > current_key:
            copied[j + 1] = copied[j]
            j -= 1
        copied[j + 1] = current
    return copied


def check_in(passengers, raw_ticket, raw_group, raw_seat):
    ticket = normalize_ticket(raw_ticket)
    if ticket is None:
        return False, "Mã vé phải có dạng VJ và 4 chữ số"
    for p in passengers:
        if p[0] == ticket:
            return False, f"Hành khách đã check-in: {ticket}"
    group = normalize_group(raw_group)
    if group is None:
        return False, "Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường"
    seat = parse_seat(raw_seat)
    if seat is None:
        return False, "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F"
    for p in passengers:
        if p[2] == seat:
            return False, f"Ghế {seat} đã có người"
    passengers.append([ticket, group, seat])
    return True, f"Đã check-in {ticket}"


def board_passengers(passengers, raw_k):
    total = len(passengers)
    if total == 0:
        return False, [], "Không còn khách chờ"
    k = parse_k(raw_k, total)
    if k is None:
        return False, [], f"Số khách phải từ 1 đến {total}"
    ordered = sort_passengers(passengers)
    invited = [p[0] for p in ordered[:k]]
    invited_set = set(invited)
    passengers[:] = [p for p in passengers if p[0] not in invited_set]
    return True, invited, f"Mời lên máy bay: {', '.join(invited)}"
