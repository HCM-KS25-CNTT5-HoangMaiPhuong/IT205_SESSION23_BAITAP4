def normalize_student_names(records):
    print("\n--- CHUẨN HÓA TÊN SINH VIÊN ---")

    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    for student in records:
        name = student["name"]

        normalized_name = " ".join(name.strip().split()).title()

        student["name"] = normalized_name

        print(
            f"{student['student_id']}: "
            f"{student['name']}"
        )

    print(">> Đã chuẩn hóa toàn bộ tên sinh viên.")