"""Bảng thi đua tài xế FUTA: xếp nhiều tiêu chí bằng sorted, key và tính ổn định."""

RULES = ("thi đua", "danh bạ")


def normalize(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ thường."""
    return text.strip().lower()


def valid_drivers(drivers):
    """Trả (list tài xế hợp lệ, list thông báo bỏ qua); điểm phải từ 0 đến 5, số chuyến không âm."""
    valid = []
    skipped = []
    for driver in drivers:
        code = driver[0]
        trips = driver[2]
        rating = driver[3]
        if rating < 0 or rating > 5:
            skipped.append(f"Bỏ qua {code}: điểm {rating}")
        elif trips < 0:
            skipped.append(f"Bỏ qua {code}: số chuyến {trips}")
        else:
            valid.append(driver)
    return valid, skipped


def rank_drivers(drivers, rule):
    """List mã tài xế theo quy tắc; quy tắc sai trả thông báo "Quy tắc không hợp lệ: ..."."""
    normalized_rule = normalize(rule)
    if normalized_rule not in RULES:
        return "Quy tắc không hợp lệ: " + normalized_rule
    if normalized_rule == "thi đua":
        ranked = sorted(drivers, key=lambda driver: (-driver[3], -driver[2], driver[0]))
    else:
        # Xếp mã tăng trước; lượt tên giảm sau giữ thứ tự mã nhờ sorted ổn định.
        code_order = sorted(drivers, key=lambda driver: driver[0])
        ranked = sorted(code_order, key=lambda driver: driver[1], reverse=True)
    return [driver[0] for driver in ranked]


def board(drivers, rule, k):
    """Bảng k dòng "1. TX098 Hưng 4.9 điểm, 61 chuyến" sau khi bỏ bản ghi lỗi, rồi các dòng "Bỏ qua ..."."""
    normalized_rule = normalize(rule)
    if normalized_rule not in RULES:
        return ["Quy tắc không hợp lệ: " + normalized_rule]
    valid, skipped = valid_drivers(drivers)
    codes = rank_drivers(valid, normalized_rule)
    ranked_by_code = {}
    for driver in valid:
        ranked_by_code[driver[0]] = driver
    lines = []
    limit = max(0, k)
    for index in range(min(limit, len(codes))):
        driver = ranked_by_code[codes[index]]
        lines.append(f"{index + 1}. {driver[0]} {driver[1]} {driver[3]} điểm, {driver[2]} chuyến")
    for message in skipped:
        lines.append(message)
    return lines


if __name__ == "__main__":
    drivers = [("TX204", "Minh", 52, 4.8), ("TX117", "Khang", 61, 4.9), ("TX309", "Long", 48, 4.8),
               ("TX150", "Minh", 52, 4.8), ("TX221", "Tâm", 40, 4.6), ("TX098", "Hưng", 61, 4.9),
               ("TX999", "Phúc", 30, 5.5)]
    print("\n".join(board(drivers, "Thi đua", 4)))
    print("Danh bạ:", rank_drivers(valid_drivers(drivers)[0], " danh bạ "))
    print(board(drivers, "doanh thu", 3))
    print(len(board(drivers, "thi đua", 0)), len(board(drivers, "thi đua", 99)))
