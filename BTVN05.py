print("===================================================")
print("   KIOSK PHÂN LUỒNG TỰ PHỤC VỤ - SỨC KHỎE VÀNG    ")
print("===================================================\n")


patient_name = input("1. Nhập họ và tên bệnh nhân (Ví dụ: Nguyễn Văn A): ").strip()

patient_age = int(input("2. Nhập tuổi bệnh nhân (Ví dụ: 28): "))
spo2_level = int(input("3. Nhập nồng độ oxy trong máu SpO2 % (Ví dụ: 96): "))
heart_rate = int(input("4. Nhập nhịp tim - nhịp/phút (Ví dụ: 80): "))


has_insurance = input("5. Bạn có thẻ Bảo hiểm Y tế không? (Chỉ gõ 'yes' hoặc 'no'): ").strip().lower()

print("\n" + "-" * 50 + "\n")


triage_status = ""
triage_note = ""

if spo2_level < 90 or heart_rate > 120:
    triage_status = "BÁO ĐỘNG ĐỎ (CẤP CỨU KHẨN)"
    triage_note = "Nguy kịch! Hệ thống đã phát tín hiệu đến bác sĩ trực. Di chuyển thẳng vào phòng hồi sức."
elif (90 <= spo2_level <= 95) or (100 <= heart_rate <= 120):
    triage_status = "BÁO ĐỘNG VÀNG (THEO DÕI SÁT)"
    triage_note = "Chỉ số bất thường. Vui lòng ngồi tại khu vực ưu tiên, điều dưỡng sẽ hỗ trợ ngay."
else:
    triage_status = "XANH (KHÁM THƯỜNG)"
    triage_note = "Các chỉ số an toàn. Vui lòng chờ STT và khám theo lượt tại sảnh chính."


hospital_fee = 500000 # Mức phí cơ bản
fee_reason = "Thu 100% (Đối tượng thông thường)"

if patient_age < 6 or patient_age >= 80:
    hospital_fee = 0
    fee_reason = "Miễn phí 100% (Ưu tiên Trẻ em < 6 tuổi hoặc Người già >= 80 tuổi)"
elif has_insurance == "yes":
    hospital_fee = 250000
    fee_reason = "Giảm 50% (Đối tượng có thẻ Bảo hiểm Y tế)"




print("==================================================")
print("           PHIẾU KHÁM BỆNH ĐIỆN TỬ               ")
print("==================================================")
print(f"Bệnh nhân   : {patient_name}")
print(f"Tuổi        : {patient_age} tuổi")
print(f"Trạng thái  : [ {triage_status} ]")
print(f"Hướng dẫn   : {triage_note}")
print("-" * 50)
print(f"Tạm ứng phí : {hospital_fee} VNĐ")
print(f"Ghi chú phí : {fee_reason}")
print("==================================================\n")

print("----------------- LOG HỆ THỐNG -----------------")
print(f"Biến 'patient_name'  - Giá trị: '{patient_name}' - Kiểu: {type(patient_name)}")
print(f"Biến 'patient_age'   - Giá trị: {patient_age} - Kiểu: {type(patient_age)}")
print(f"Biến 'spo2_level'    - Giá trị: {spo2_level} - Kiểu: {type(spo2_level)}")
print(f"Biến 'heart_rate'    - Giá trị: {heart_rate} - Kiểu: {type(heart_rate)}")
print(f"Biến 'has_insurance' - Giá trị: '{has_insurance}' - Kiểu: {type(has_insurance)}")
print("------------------------------------------------")