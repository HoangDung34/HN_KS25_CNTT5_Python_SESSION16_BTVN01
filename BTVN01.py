'''
1. Phân tích lỗi
    1.1. Tại sao hai dòng lệnh raw_diagnosis.strip() và raw_diagnosis.title() trong hàm không hề làm thay đổi giá trị của biến raw_diagnosis?
        vì raw_diagnosis là chuỗi bất biến Các hàm xử lý chuỗi như strip(), title(), upper()... không làm thay đổi chuỗi gốc mà sẽ sinh ra chuỗi mới.
        Nếu không gán lại giá trị, chuỗi ban đầu vẫn giữ nguyên

    1.2. Để các hàm xử lý chuỗi ở trên thực sự phát huy tác dụng và chuỗi mới được lưu lại, ta cần sửa lại cú pháp gán biến như thế nào?
        Để các hàm xử lý chuỗi ở trên thực sự phát huy tác dụng ta cần sửa:
            raw_diagnosis = raw_diagnosis.strip().title()
    
    1.3. Phương thức extend() của List hoạt động như thế nào khi tham số truyền vào là một chuỗi văn bản (String)? Tại sao kết quả in ra lại xuất hiện các ký tự 'v', 'i', 'E', 'm' nằm rời rạc?
        extend() thêm từng phần tử của iterable vào list
        String là một iterable nên mỗi ký tự được xem là một phần tử riêng

    1.4. Để khắc phục lỗi "vỡ vụn" chữ cái và đưa nguyên vẹn một chuỗi (ví dụ: "Viem Phe Quan") vào danh sách, ta cần thay thế extend() bằng phương thức nào của List?
        Thay extend() bằng append()
'''

# 2. Sửa lỗi
# Danh sách chẩn đoán hiện tại của bệnh nhân Nguyễn Văn A
patient_diagnoses = ["Sốt Xuất Huyết"]
# Hàm chuẩn hóa tên bệnh và thêm vào hồ sơ
def add_diagnosis(raw_diagnosis, current_list):
    # Cố gắng chuẩn hóa tên bệnh
    raw_diagnosis = raw_diagnosis.strip().title()
    # Thêm chẩn đoán vào danh sách bệnh án
    current_list.append(raw_diagnosis)
    return current_list

# Bác sĩ nhập thêm một chẩn đoán mới bị lỗi định dạng
new_diagnosis = "  viEm phE QUan  "

# Gọi hàm để xử lý và cập nhật hồ sơ
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)