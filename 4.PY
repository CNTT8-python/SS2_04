age = int(input("Nhập tuổi của bệnh nhân (Age): "))
systolic_bp = int(input("Nhập huyết áp tâm thu (Systolic Blood Pressure - mmHg): "))
blood_sugar = int(input("Nhập chỉ số đường huyết (Blood Sugar - mg/dL): "))

if age < 0 or systolic_bp < 0 or blood_sugar < 0:
    print("\n" + "!"*5 + " THÔNG BÁO LỖI HỆ THỐNG " + "!"*5)
    print("Dữ liệu nhập vào không hợp lệ (Các chỉ số sinh hiệu không thể âm)!")
    print("Vui lòng kiểm tra và nhập lại dữ liệu.")
else:
    is_age_valid = age < 75
    is_bp_valid = 90 <= systolic_bp <= 140
    is_sugar_valid = blood_sugar < 150

    print("\n" + "="*20 + " KẾT QUẢ SÀNG LỌC " + "="*20)

    if is_age_valid and is_bp_valid and is_sugar_valid:
        print("KẾT LUẬN: ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
        print("Hệ thống đã phê duyệt hồ sơ. Sẵn sàng chuyển bệnh nhân vào phòng mổ.")
    else:
        print("KẾT LUẬN: TỪ CHỐI PHẪU THUẬT")
        print("Lý do chi tiết các chỉ số không đạt chuẩn:")
        
        if not is_age_valid:
            print(f"  [-] Tuổi hiện tại là {age}: Vượt ngưỡng an toàn cho phép (< 75 tuổi).")
        if not is_bp_valid:
            print(f"  [-] Huyết áp tâm thu là {systolic_bp} mmHg: Nằm ngoài khoảng an toàn (90 - 140 mmHg).")
        if not is_sugar_valid:
            print(f"  [-] Đường huyết hiện tại là {blood_sugar} mg/dL: Vượt ngưỡng an toàn (< 150 mg/dL).")
            
    print("="*58)