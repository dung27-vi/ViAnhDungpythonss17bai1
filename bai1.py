def input_and_clean_logs():
    """
    Chức năng 1: Nhập và làm sạch dữ liệu log thô.
    - Xóa các ký tự đặc biệt (!, @, #, $) bằng maketrans và translate.
    - Tách các log bằng dấu chấm phẩy (;) và lưu vào danh sách raw_logs.
    """
    global raw_logs
    print("\n--- NẠP DỮ LIỆU LOG ---")
    
    raw_string = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")
    
    translation_table = str.maketrans('', '', '!@#$')
    
    cleaned_string = raw_string.translate(translation_table)

    raw_logs = [log.strip() for log in cleaned_string.split(';') if log.strip()]
    
    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")


def filter_critical_logs():
    """
    Chức năng 2: Lọc các Log cảnh báo mức độ cao.
    - Bẫy dữ liệu: Báo lỗi nếu raw_logs trống.
    - Sử dụng List Comprehension để lọc các log chứa 'ERROR' hoặc 'CRITICAL'.
    """
    global raw_logs, processed_logs
    print("\n--- LỌC CẢNH BÁO ---")
    
    # Bẫy 1: Dữ liệu rỗng
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return
    
    # Bắt buộc dùng List Comprehension
    processed_logs = [
        log for log in raw_logs 
        if "ERROR" in log.upper() or "CRITICAL" in log.upper()
    ]
    
    print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
    for log in processed_logs:
        print(f"- {log}")


def mask_ip_addresses():
    """
    Chức năng 3: Mã hóa địa chỉ IP (Masking).
    - Tìm và che giấu 2 dải số cuối của IP trong các log nguy hiểm.
    - Return danh sách log đã mã hóa.
    """
    global raw_logs, processed_logs
    print("\n--- MÃ HÓA IP ---")

    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return []
        
    if not processed_logs:
        print("Không có log cảnh báo nguy hiểm nào để xử lý.")
        return []

    masked_logs = []
    
    for log in processed_logs:
        words = log.split()
        new_words = []
        
        for word in words:
            parts = word.split('.')
            if len(parts) == 4 and all(part.isdigit() for part in parts):
                masked_ip = '.'.join(parts[:2] + ['*', '*'])
                new_words.append(masked_ip)
            else:
                new_words.append(word)

        masked_logs.append(' '.join(new_words))
        
    print("Báo cáo log an toàn:")
    for index, log in enumerate(masked_logs, 1):
        print(f"{index}. {log}")
        
    return masked_logs


def start_system():
    """
    Chức năng điều hướng chính của hệ thống.
    """
    while True:
        print("\n============= SECURITY LOG ANALYZER =============")
        print("1. Nhập và làm sạch dữ liệu Log thô")
        print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
        print("3. Mã hóa địa chỉ IP (Masking)")
        print("4. Đóng hệ thống")
        print("=================================================")
        
        choice = input("Chọn chức năng (1-4): ")
        
        if choice == '1':
            input_and_clean_logs()
        elif choice == '2':
            filter_critical_logs()
        elif choice == '3':
            mask_ip_addresses()
        elif choice == '4':
            print("Đóng hệ thống. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 4.")

if __name__ == "__main__":
    start_system()