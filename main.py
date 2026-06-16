from colorama import init

from data.students import student_records

from reports.report_generator import (
    display_student_scores,
    export_learning_report
)

import utils.string_utils as su

from utils.random_utils import (
    generate_assignment_code
)

init(autoreset=True)


def display_menu():
    print(
        "\n===== HỆ THỐNG TIỆN ÍCH "
        "HỌC TẬP RIKKEI ACADEMY ====="
    )
    print(
        "1. Xem danh sách sinh viên "
        "và điểm trung bình"
    )
    print(
        "2. Chuẩn hóa tên sinh viên"
    )
    print(
        "3. Sinh mã bài tập ngẫu nhiên"
    )
    print(
        "4. Xuất báo cáo học tập"
    )
    print(
        "5. Thoát chương trình"
    )
    print(
        "===================================================="
    )


def main():
    while True:
        display_menu()

        try:
            choice = int(
                input(
                    "Chọn chức năng (1-5): "
                )
            )

            match choice:

                case 1:
                    display_student_scores(
                        student_records
                    )

                case 2:
                    su.normalize_student_names(
                        student_records
                    )

                case 3:
                    print(
                        "\n--- SINH MÃ BÀI TẬP ---"
                    )

                    print(
                        "Mã bài tập của bạn là:",
                        generate_assignment_code()
                    )

                case 4:
                    export_learning_report(
                        student_records
                    )

                case 5:
                    print(
                        "Cảm ơn bạn đã sử dụng hệ thống!"
                    )
                    break

                case _:
                    print(
                        "Chức năng không hợp lệ. "
                        "Vui lòng chọn từ 1 đến 5."
                    )

        except ValueError:
            print(
                "Chức năng không hợp lệ. "
                "Vui lòng chọn từ 1 đến 5."
            )


if __name__ == "__main__":
    main()