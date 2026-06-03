playlist = []

while True:
    print("\n" + "="*45)
    print("   HỆ THỐNG QUẢN LÝ DANH SÁCH PHÁT NHẠC   ")
    print("="*45)
    print("1. Thêm bài hát vào danh sách phát")
    print("2. Xem danh sách phát")
    print("3. Xóa bài hát khỏi danh sách")
    print("4. Sắp xếp và Trích xuất danh sách")
    print("5. Thoát chương trình")
    print("="*45)
    
    choice = input("Nhập lựa chọn của bạn (1-5): ")
    
    match choice:
        case "1":
            print("\n--- THÊM BÀI HÁT ---")
            print("1. Thêm bài hát vào cuối danh sách")
            print("2. Chèn bài hát vào vị trí cụ thể")
            sub_choice = input("Chọn cách thêm (1-2): ")
            
            if sub_choice == "1":
                song_name = input("Nhập tên bài hát: ")
                playlist.append(song_name)
                print(f"=> Thêm thành công! Playlist hiện có {len(playlist)} bài hát.")
                
            elif sub_choice == "2":
                song_name = input("Nhập tên bài hát: ")
                pos_input = input("Nhập số thứ tự muốn chèn: ")
                
                # Kiểm tra xem người dùng có nhập đúng số hay không bằng .isdigit()
                if pos_input.isdigit():
                    pos = int(pos_input)
                    index = pos - 1
                    
                    if index < 0 or index > len(playlist):
                        print("=> Lỗi: Vị trí không hợp lệ.")
                    else:
                        playlist.insert(index, song_name)
                        print(f"=> Chèn thành công! Playlist hiện có {len(playlist)} bài hát.")
                else:
                    print("=> Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
            else:
                print("=> Lựa chọn không hợp lệ!")

        case "2":
            if not playlist:
                print("\n=> Danh sách phát hiện đang trống!")
                continue
                
            print("\n--- DANH SÁCH PHÁT CỦA BẠN ---")
            for index, song in enumerate(playlist, start=1):
                print(f"{index}. {song}")

        case "3":
            if not playlist:
                print("\n=> Danh sách phát hiện đang trống!")
                continue
                
            print("\n--- XÓA BÀI HÁT ---")
            print("1. Xóa theo tên bài hát")
            print("2. Xóa theo số thứ tự")
            sub_choice = input("Chọn cách xóa (1-2): ")
            
            if sub_choice == "1":
                song_name = input("Nhập tên bài hát cần xóa: ")
                if song_name in playlist:
                    playlist.remove(song_name)
                    print(f"=> Đã xóa bài hát '{song_name}' khỏi danh sách.")
                else:
                    print("=> Lỗi: Không tìm thấy bài hát trong danh sách phát.")
                    
            elif sub_choice == "2":
                pos_input = input("Nhập số thứ tự bài hát cần xóa: ")
                
                # Kiểm tra xem người dùng có nhập đúng số hay không bằng .isdigit()
                if pos_input.isdigit():
                    pos = int(pos_input)
                    index = pos - 1
                    
                    if index < 0 or index >= len(playlist):
                        print("=> Lỗi: Vị trí không hợp lệ.")
                    else:
                        deleted_song = playlist.pop(index)
                        print(f"=> Đã xóa bài hát '{deleted_song}' khỏi danh sách.")
                else:
                    print("=> Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
            else:
                print("=> Lựa chọn không hợp lệ!")

        case "4":
            if not playlist:
                print("\n=> Danh sách phát hiện đang trống!")
                continue
                
            print("\n--- SẮP XẾP & TRÍCH XUẤT ---")
            print("1. Sắp xếp danh sách (A-Z)")
            print("2. Sắp xếp danh sách (Z-A)")
            print("3. Nghe thử 3 bài hát đầu tiên")
            sub_choice = input("Lựa chọn của bạn (1-3): ")
            
            if sub_choice == "1":
                playlist.sort()
                print("=> Đã sắp xếp danh sách từ A-Z thành công!")
            elif sub_choice == "2":
                playlist.sort(reverse=True)
                print("=> Đã sắp xếp danh sách từ Z-A thành công!")
            elif sub_choice == "3":
                print("\n=> Đang phát 3 bài hát đầu tiên:")
                for index, song in enumerate(playlist[:3], start=1):
                    print(f"🎵 {index}. {song}")
            else:
                print("=> Lựa chọn không hợp lệ!")

        case "5":
            print("\n=> Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
            break
            
        case _:
            print("\n=> Lựa chọn không hợp lệ, vui lòng nhập số nguyên từ 1 đến 5.")
            
            
            
# 1. Input / Output

# Input: Lựa chọn chức năng (1-5), Tên bài hát (Chuỗi/String), Vị trí chèn/xóa (Số nguyên).

# Output: Trạng thái playlist được cập nhật (theo thời gian thực), các thông báo thành công hoặc báo lỗi (Bẫy dữ liệu).

# 2. Đề xuất giải pháp

# Cấu trúc lưu trữ: Dùng List (mảng 1 chiều) vì dữ liệu cần duy trì thứ tự và dễ dàng thêm/bớt.

# Điều khiển luồng: Dùng while True để giữ Menu luôn chạy; match...case để rẽ nhánh chức năng.

# Các hàm sử dụng: .append() / .insert() (Thêm), .remove() / .pop() (Xóa), .sort() (Sắp xếp), len() (Lấy độ dài).

# Xử lý Bẫy (Edge cases):

# Dùng hàm .isdigit() của chuỗi để chặn lỗi nhập chữ thay vì nhập số (Bẫy 4).

# Dùng toán tử in kiểm tra bài hát tồn tại trước khi xóa (Bẫy 2).

# Dùng câu lệnh if not playlist: chặn thao tác nếu list rỗng (Bẫy 1).

# 3. Thiết kế thuật toán (Luồng chạy chính)

# Bước 1: Khởi tạo danh sách rỗng playlist = [].

# Bước 2: Mở vòng lặp vô hạn while True, in Menu chính -> Yêu cầu nhập lựa chọn.

# Bước 3: Điều hướng bằng match...case:

# Case 1 (Thêm): Đưa xuống cuối list hoặc chèn vào index do người dùng nhập.

# Case 2 (Xem): Duyệt vòng lặp for để in ra danh sách bài hát kèm số thứ tự.

# Case 3 (Xóa): Xóa theo tên hoặc rút bài hát ra theo vị trí index.

# Case 4 (Sắp xếp): Gọi .sort() / .sort(reverse=True) hoặc cắt mảng [:3] để trích xuất 3 bài đầu.

# Case 5 (Thoát): Dùng lệnh break thoát chương trình.

# Case _ (Mặc định): Bắt lỗi nếu nhập sai ngoài các số 1-5.