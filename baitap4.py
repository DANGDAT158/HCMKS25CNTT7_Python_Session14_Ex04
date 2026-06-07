student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]


def calculate_average(student):
    return (
        student["math"]
        + student["physics"]
        + student["chemistry"]
    ) / 3


def get_rank(avg):
    if avg >= 8:
        return "Giỏi"
    elif avg >= 6.5:
        return "Khá"
    elif avg >= 5:
        return "Trung bình"
    else:
        return "Yếu"


def display_grades(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("\n--- BẢNG ĐIỂM SINH VIÊN ---")

    for i, student in enumerate(records, start=1):
        avg = calculate_average(student)
        rank = get_rank(avg)

        print(
            f"{i}. [{student['student_id']}] {student['name']} | "
            f"Toán: {student['math']} | "
            f"Lý: {student['physics']} | "
            f"Hóa: {student['chemistry']} | "
            f"ĐTB: {avg:.2f} - {rank}"
        )


def update_student_score(records):
    student_id = input(
        "Nhập mã sinh viên cần cập nhật: "
    ).strip().upper()

    student = None

    for item in records:
        if item["student_id"] == student_id:
            student = item
            break

    if student is None:
        print(
            f"Không tìm thấy sinh viên mang mã {student_id} trong hệ thống!"
        )
        return

    while True:
        subject = input(
            "Chọn môn (1-Toán 2-Lý 3-Hóa): "
        )

        if subject in ["1", "2", "3"]:
            break

    while True:
        try:
            score = float(input("Nhập điểm mới: "))

            if 0 <= score <= 10:
                break

            print(
                "Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!"
            )

        except ValueError:
            print("Vui lòng nhập số!")

    match subject:
        case "1":
            student["math"] = score
            print(
                f"Đã cập nhật điểm Toán của sinh viên '{student['name']}' thành {score}"
            )

        case "2":
            student["physics"] = score
            print(
                f"Đã cập nhật điểm Lý của sinh viên '{student['name']}' thành {score}"
            )

        case "3":
            student["chemistry"] = score
            print(
                f"Đã cập nhật điểm Hóa của sinh viên '{student['name']}' thành {score}"
            )


def generate_report(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    total = len(records)
    passed = 0
    failed = 0

    for student in records:
        avg = calculate_average(student)

        if avg >= 5:
            passed += 1
        else:
            failed += 1

    print("\n--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total}")
    print(
        f"Số lượng qua môn: {passed} sinh viên ({passed / total * 100:.2f}%)"
    )
    print(
        f"Số lượng trượt: {failed} sinh viên ({failed / total * 100:.2f}%)"
    )


def find_valedictorian(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    best = records[0]
    best_avg = calculate_average(best)

    for student in records[1:]:
        avg = calculate_average(student)

        if avg > best_avg:
            best = student
            best_avg = avg

    print("\n--- VINH DANH THỦ KHOA ---")
    print(
        f"Sinh viên: {best['name']} (Mã: {best['student_id']})"
    )
    print(f"Điểm Trung Bình: {best_avg:.2f}")
    print(
        "Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!"
    )


while True:

    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====")
    print("1. Xem bảng điểm và học lực")
    print("2. Cập nhật điểm thi sinh viên")
    print("3. Báo cáo thống kê")
    print("4. Tìm sinh viên Thủ khoa")
    print("5. Thoát chương trình")

    choice = input("Chọn chức năng (1-5): ")

    match choice:
        case "1":
            display_grades(student_records)

        case "2":
            update_student_score(student_records)

        case "3":
            generate_report(student_records)

        case "4":
            find_valedictorian(student_records)

        case "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")

