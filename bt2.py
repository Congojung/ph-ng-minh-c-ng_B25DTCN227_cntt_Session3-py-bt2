print("---- HE THONG GUI EMAIL THUONG TET ----")

# Vong lap chay dung 3 lan cho 3 nhan vien
for employee_number in range(1, 4):
    print("---- Dang xu ly nhan vien so", employee_number, "----")

    # Yeu cau ke toan nhap du lieu
    working_days = int(input("Nhap so ngay cong trong thang: "))

    # Kiem tra dieu kien
    if working_days == 0:
        print("CANH BAO: Nhan vien nghi ca thang. Khong xet duyet thuong.")
        # SUA LOI: them continue de bo qua phan tinh thuong va gui email
        continue

    # Chi tinh thuong va gui email neu ngay cong > 0
    bonus_amount = working_days * 200000
    print("> Da gui Email: Chuc mung nhan duoc", bonus_amount, "VND tien thuong!")
    print("________________________________________\n")

print("Da hoan tat qua trinh duyet thuong cho 3 nhan vien!")
