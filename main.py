def calculate_bonus(matches, mmr):
    """Tính toán tiền thưởng RP."""
    return (matches * 10) + (int(mmr) * 0.5)

def process_rewards(player_records):
    """Xử lý danh sách và tính thưởng cho từng tuyển thủ."""
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    
    for record in player_records:
        try:
            # Giải nén tuple hoặc truy cập theo chỉ số
            name = record[0]
            matches = record[1]
            mmr = record[2] # Gây IndexError nếu thiếu
            
            bonus = calculate_bonus(matches, mmr)
            print(f"Tuyển thủ {name} nhận được {bonus} RP")
            
        except IndexError:
            print(f"Tuyển thủ {record[0]}: Lỗi - Hồ sơ bị thiếu thông tin!")
        except ValueError:
            print(f"Tuyển thủ {record[0]}: Lỗi - Dữ liệu MMR không hợp lệ!")
            
    print("--- HOÀN TẤT ---")

# Dữ liệu
data = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A")
]

process_rewards(data)