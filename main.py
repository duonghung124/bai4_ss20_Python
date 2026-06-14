import logging

logging.basicConfig(
    filename='roster_app.log',
    level=logging.INFO,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

roster = [
    {"player_id": "P01", "name": "Faker", "role": "Mid Lane", "salary": 5000.0, "status": "Active"},
    {"player_id": "P02", "name": "Oner", "role": "Jungle", "salary": 3500.0, "status": "Active"},
    {"player_id": "P03", "name": "Ruler", "role": "ADC", "salary": 6000.0, "status": "Benched"}
]

def calculate_actual_pay(player_dict):
    """Tính toán lương thực nhận của tuyển thủ dựa trên trạng thái."""
    if 'salary' not in player_dict:
        raise KeyError('salary')
    
    salary = player_dict['salary']
    status = player_dict.get('status', 'Unknown')
    
    if status == 'Benched':
        return salary * 0.5
    return salary

def display_roster(roster_list):
    """Chức năng 1: Hiển thị danh sách đội hình."""
    if not roster_list:
        print("\nĐội hình hiện đang trống.")
        logging.info("Coach viewed the team roster. (Empty)")
        return

    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print(f"{'ID':<8} | {'Tên tuyển thủ':<20} | {'Vị trí':<15} | {'Lương':<12} | {'Trạng thái'}")
    print("-" * 80)
    
    for p in roster_list:
        try:
            status = p.get('status', 'Unknown')
            name_display = f"{p['name']} [DỰ BỊ]" if status == "Benched" else p['name']
            print(f"{p['player_id']:<8} | {name_display:<20} | {p['role']:<15} | {p['salary']:<12,.1f} | {status}")
        except KeyError:
            continue

    logging.info("Coach viewed the team roster.")

def sign_player(roster_list):
    """Chức năng 2: Chiêu mộ tuyển thủ mới."""
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    p_id = input("Nhập mã tuyển thủ: ").strip().upper()
    
    # Check trùng ID
    if any(p.get('player_id') == p_id for p in roster_list):
        print(f"\nLỗi: Mã tuyển thủ {p_id} đã tồn tại.")
        logging.warning(f"Failed to sign player - Duplicate player ID {p_id}")
        return

    name = input("Nhập tên tuyển thủ: ").strip()
    role = input("Nhập vị trí thi đấu: ").strip()

    while True:
        try:
            salary_input = input("Nhập mức lương hàng tháng: ")
            salary = float(salary_input)
            if salary <= 0:
                print("\nLương phải là số dương. Vui lòng nhập lại.")
            else:
                break
        except ValueError:
            print("\nLương phải là số. Vui lòng nhập lại.")
            logging.warning("Failed to sign player - Invalid salary input")

    roster_list.append({
        "player_id": p_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    })
    print(f"\nThành công: Đã chiêu mộ tuyển thủ {name}.")
    logging.info(f"Signed new player {name} with salary {salary}")

def update_player_status(roster_list):
    """Chức năng 3: Cập nhật lương và trạng thái."""
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")
    p_id = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()

    player = next((p for p in roster_list if p.get('player_id') == p_id), None)
    if not player:
        print(f"\nKhông tìm thấy tuyển thủ mang mã {p_id}.")
        logging.warning(f"Failed to update player - Player ID {p_id} not found")
        return

    print(f"\nTuyển thủ: {player.get('name')}")
    print(f"Vị trí: {player.get('role')}")
    print(f"Lương hiện tại: {player.get('salary', 0):,.1f}")
    print(f"Trạng thái hiện tại: {player.get('status', 'Unknown')}")

    print("\nBạn muốn cập nhật:")
    print("1. Cập nhật lương")
    print("2. Cập nhật trạng thái thi đấu")
    choice = input("Chọn chức năng cập nhật (1-2): ").strip()

    if choice == '1':
        while True:
            try:
                new_salary = float(input("Nhập mức lương mới: "))
                if new_salary <= 0:
                    print("Lương phải là số dương. Vui lòng nhập lại.")
                else:
                    old_salary = player['salary']
                    player['salary'] = new_salary
                    print(f"\nThành công: Đã cập nhật lương cho tuyển thủ {p_id}.")
                    logging.info(f"Updated player {p_id} salary from {old_salary} to {new_salary}")
                    break
            except ValueError:
                print("Lương phải là số. Vui lòng nhập lại.")
    elif choice == '2':
        print("\nChọn trạng thái mới:")
        print("1. Active")
        print("2. Benched")
        status_choice = input("Nhập lựa chọn trạng thái (1-2): ").strip()
        if status_choice == '1':
            player['status'] = 'Active'
            print(f"\nThành công: Đã cập nhật trạng thái cho tuyển thủ {p_id}.")
            logging.info(f"Updated player {p_id} status to Active")
        elif status_choice == '2':
            player['status'] = 'Benched'
            print(f"\nThành công: Đã cập nhật trạng thái cho tuyển thủ {p_id}.")
            logging.info(f"Updated player {p_id} status to Benched")
        else:
            print("Lựa chọn không hợp lệ.")
    else:
        print("Lựa chọn không hợp lệ.")

def generate_payroll_report(roster_list):
    """Chức năng 4: In báo cáo quỹ lương."""
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    if not roster_list:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        logging.info("Generated monthly payroll report. Total: 0.0")
        return

    print(f"{'ID':<8} | {'Tên tuyển thủ':<15} | {'Trạng thái':<10} | {'Lương gốc':<12} | {'Lương thực nhận'}")
    print("-" * 80)
    total_payroll = 0.0

    for p in roster_list:
        try:
            actual_pay = calculate_actual_pay(p)
            total_payroll += actual_pay
            status = p.get('status', 'Unknown')
            print(f"{p['player_id']:<8} | {p['name']:<15} | {status:<10} | {p['salary']:<12,.1f} | {actual_pay:,.1f}")
        except KeyError as e:
            print("-" * 80)
            print(f"Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
            logging.error(f"Missing key while generating payroll report: {e.args[0]}")
            print("-" * 80)
            print("Tổng quỹ lương hàng tháng: 0.0")
            return

    print("-" * 80)
    print(f"Tổng quỹ lương hàng tháng: {total_payroll:,.1f}")
    logging.info(f"Generated monthly payroll report. Total: {total_payroll}")

def main_menu():
    while True:
        print("\n" + "="*5 + " HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS " + "="*5)
        print("1. Xem đội hình thi đấu hiện tại")
        print("2. Chiêu mộ tuyển thủ mới")
        print("3. Cập nhật lương & Trạng thái thi đấu")
        print("4. Báo cáo quỹ lương hàng tháng")
        print("5. Thoát hệ thống")
        print("=" * 50)
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == '1':
            display_roster(roster)
        elif choice == '2':
            sign_player(roster)
        elif choice == '3':
            update_player_status(roster)
        elif choice == '4':
            generate_payroll_report(roster)
        elif choice == '5':
            print("Thoát hệ thống. Tạm biệt!")
            logging.info("System shutting down.")
            break
        else:
            print("Vui lòng chọn từ 1 đến 5.")

if __name__ == "__main__":
    main_menu()