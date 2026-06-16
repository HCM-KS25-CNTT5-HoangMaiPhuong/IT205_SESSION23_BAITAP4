from datetime import datetime

from colorama import Fore
from colorama import Style

from utils.score_utils import (
    calculate_average,
    classify_student
)


def display_student_scores(records):
    print("\n--- DANH SÁCH ĐIỂM SINH VIÊN ---")

    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    for index, student in enumerate(records, start=1):

        average = calculate_average(
            student["scores"]
        )

        ranking = classify_student(
            average
        )

        print(
            f"{index}. "
            f"[{student['student_id']}] "
            f"{student['name']} | "
            f"Điểm: {student['scores']} | "
            f"ĐTB: {average:.2f} - "
            f"{ranking}"
        )

    print("-" * 40)


def export_learning_report(records):
    print("\n--- XUẤT BÁO CÁO HỌC TẬP ---")

    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    total_students = len(records)

    passed_students = 0
    failed_students = 0

    for student in records:
        average = calculate_average(
            student["scores"]
        )

        if average >= 5:
            passed_students += 1
        else:
            failed_students += 1

    report_time = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    with open(
        "learning_report.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(
            "===== BÁO CÁO HỌC TẬP =====\n"
        )

        file.write(
            f"Thời gian tạo: {report_time}\n"
        )

        file.write(
            f"Tổng số sinh viên: "
            f"{total_students}\n"
        )

        file.write(
            f"Số sinh viên đạt yêu cầu: "
            f"{passed_students}\n"
        )

        file.write(
            f"Số sinh viên cần cải thiện: "
            f"{failed_students}\n"
        )

    print(
        f"Tổng số sinh viên: "
        f"{total_students}"
    )

    print(
        f"Số sinh viên đạt yêu cầu: "
        f"{passed_students}"
    )

    print(
        f"Số sinh viên cần cải thiện: "
        f"{failed_students}"
    )

    print(
        Fore.GREEN +
        ">> Đã xuất báo cáo ra file "
        "learning_report.txt" +
        Style.RESET_ALL
    )