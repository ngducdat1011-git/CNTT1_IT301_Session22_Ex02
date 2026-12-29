"""Chương trình menu dòng lệnh lịch khám Bệnh viện Tâm Anh. Chạy: python main.py"""
from lich_kham import make_visits, check_doctor, check_time, visits_of, add_visit


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TÂM ANH - LỊCH KHÁM TRONG NGÀY =====")
    print("1. Xem lịch khám")
    print("2. Tra lượt khám của bác sĩ")
    print("3. Thêm lượt khám")
    print("4. Thoát")


def show_rows(rows, start):
    """Có sẵn. In từng dòng "2. BS104 | 08:30 | BN2002" với vị trí bắt đầu start."""
    for k, (doctor, time, patient) in enumerate(rows, start):
        print("%d. %s | %s | %s" % (k, doctor, time, patient))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    visits = make_visits()
    show_menu()

    while True:
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
        except EOFError:
            break

        if choice == "1":
            show_rows(visits, 0)
        elif choice == "2":
            doctor_raw = input("Mã bác sĩ: ")
            try:
                doctor = check_doctor(doctor_raw)
                start, rows = visits_of(visits, doctor)
                if rows:
                    show_rows(rows, start)
                    end_idx = start + len(rows) - 1
                    print(f"{doctor}: {len(rows)} lượt khám, từ vị trí {start} đến {end_idx}")
                else:
                    print(f"{doctor}: chưa có lượt khám (vị trí chèn {start})")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "3":
            doctor_raw = input("Mã bác sĩ: ")
            time_raw = input("Giờ khám: ")
            patient_raw = input("Mã bệnh nhân: ")
            try:
                doctor = check_doctor(doctor_raw)
                visit_time = check_time(time_raw)
                pos = add_visit(visits, doctor, visit_time, patient_raw)
                print(f"Đã thêm {doctor} lúc {visit_time} ở vị trí {pos}")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "4":
            print(f"Lịch có {len(visits)} lượt khám. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")

        show_menu()


if __name__ == "__main__":
    main()