"""
Visualizer cho bài toán Missionaries and Cannibals
Hiển thị trực quan từng bước di chuyển
"""

import sys
import io
import time
import os

# Fix encoding for Windows console
if sys.platform == 'win32':
    try:
        if hasattr(sys.stdout, 'reconfigure'):
            sys.stdout.reconfigure(encoding='utf-8')
            sys.stderr.reconfigure(encoding='utf-8')
        else:
            sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
            sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')
    except:
        pass

from missionaries_cannibals import (
    State, MissionariesCannibalsProblem, 
    bfs_search, dfs_search, astar_search, greedy_search,
    heuristic
)


def clear_screen():
    """Xóa màn hình"""
    os.system('cls' if os.name == 'nt' else 'clear')


def draw_state(state: State, step_num: int = None, action: str = None, use_emoji: bool = True):
    """Vẽ trạng thái hiện tại bằng ASCII art"""
    
    # Tính toán số lượng
    m_left = state.m_left
    c_left = state.c_left
    m_right = state.m_right
    c_right = state.c_right
    boat_left = state.boat_side == 'left'
    
    # Ký tự để vẽ
    if use_emoji:
        m_char = "👨"
        c_char = "👹"
        boat_char = "⛵"
        safe_char = "✅"
        warn_char = "⚠️"
    else:
        m_char = "M"
        c_char = "C"
        boat_char = "B"
        safe_char = "[OK]"
        warn_char = "[!]"
    
    # Vẽ
    print("\n" + "=" * 80)
    if step_num is not None:
        print(f"BƯỚC {step_num}")
    if action:
        print(f"Hành động: {action}")
    print("=" * 80)
    print()
    
    # Header
    print(" " * 10 + "BỜ TRÁI" + " " * 15 + "SÔNG" + " " * 15 + "BỜ PHẢI")
    print(" " * 10 + "-" * 7 + " " * 15 + "~~~~~" + " " * 15 + "-" * 7)
    print()
    
    # Nhà truyền giáo
    if use_emoji:
        m_left_display = m_char * m_left + " " * (3 - m_left)
        m_right_display = m_char * m_right + " " * (3 - m_right)
    else:
        m_left_display = " ".join([m_char] * m_left) + " " * (6 - m_left * 2)
        m_right_display = " ".join([m_char] * m_right) + " " * (6 - m_right * 2)
    
    boat_display = boat_char if boat_left else " "
    print(f"  {m_char if use_emoji else 'M'} Nhà truyền giáo: [{m_left_display}] ({m_left})", end="")
    print(f"  {boat_display:^20}", end="")
    print(f"  {m_char if use_emoji else 'M'} Nhà truyền giáo: [{m_right_display}] ({m_right})")
    
    # Kẻ ăn thịt người
    if use_emoji:
        c_left_display = c_char * c_left + " " * (3 - c_left)
        c_right_display = c_char * c_right + " " * (3 - c_right)
    else:
        c_left_display = " ".join([c_char] * c_left) + " " * (6 - c_left * 2)
        c_right_display = " ".join([c_char] * c_right) + " " * (6 - c_right * 2)
    
    boat_display = boat_char if not boat_left else " "
    print(f"  {c_char if use_emoji else 'C'} Kẻ ăn thịt:      [{c_left_display}] ({c_left})", end="")
    print(f"  {boat_display:^20}", end="")
    print(f"  {c_char if use_emoji else 'C'} Kẻ ăn thịt:      [{c_right_display}] ({c_right})")
    
    print()
    
    # Vẽ sông với thuyền
    river_line = " " * 10
    if boat_left:
        river_line += " " * 20 + boat_char + " " * 20
    else:
        river_line += " " * 40 + boat_char + " " * 5
    print(river_line)
    print()
    
    # Kiểm tra an toàn
    safe_left = m_left == 0 or c_left <= m_left
    safe_right = m_right == 0 or c_right <= m_right
    
    status = []
    if not safe_left:
        status.append(f"{warn_char} Bên trái KHÔNG AN TOÀN! (C={c_left} > M={m_left})")
    if not safe_right:
        status.append(f"{warn_char} Bên phải KHÔNG AN TOÀN! (C={c_right} > M={m_right})")
    
    if safe_left and safe_right:
        if m_left + c_left == 0:
            status.append(f"{safe_char} HOÀN THÀNH! Tất cả đã qua sông an toàn!")
        else:
            status.append(f"{safe_char} Trạng thái hợp lệ và an toàn")
    
    for s in status:
        print(f"  {s}")
    
    print("=" * 80)


def visualize_solution(problem: MissionariesCannibalsProblem, solution_path: list, 
                       delay: float = 1.5, auto_play: bool = True, use_emoji: bool = True):
    """Hiển thị giải pháp từng bước"""
    
    current_state = problem.initial_state
    
    print("\n" + "=" * 80)
    print("BẮT ĐẦU TRÌNH DIỄN GIẢI PHÁP")
    print("=" * 80)
    time.sleep(1)
    
    # Hiển thị trạng thái ban đầu
    clear_screen()
    draw_state(current_state, step_num=0, action="Trạng thái ban đầu", use_emoji=use_emoji)
    time.sleep(delay)
    
    # Di chuyển từng bước
    for step_num, action in enumerate(solution_path, 1):
        clear_screen()
        
        # Tìm trạng thái tiếp theo
        successors = problem.get_successors(current_state)
        for next_state, next_action in successors:
            if next_action == action:
                # Hiển thị trạng thái trước khi di chuyển
                print("\n" + "=" * 80)
                print(f"ĐANG DI CHUYỂN...")
                print("=" * 80)
                draw_state(current_state, step_num=step_num-1, action=f"Trước: {action}", use_emoji=use_emoji)
                time.sleep(delay * 0.7)
                
                clear_screen()
                current_state = next_state
                
                # Hiển thị trạng thái sau khi di chuyển
                draw_state(current_state, step_num=step_num, action=action, use_emoji=use_emoji)
                
                if auto_play:
                    time.sleep(delay)
                else:
                    input("\nNhấn Enter để tiếp tục...")
                break
    
    # Trạng thái cuối
    clear_screen()
    draw_state(current_state, step_num=len(solution_path), action="HOÀN THÀNH!", use_emoji=use_emoji)
    print("\nTẤT CẢ ĐÃ QUA SÔNG AN TOÀN!")
    print("=" * 80)


def interactive_mode():
    """Chế độ tương tác - người dùng có thể xem từng bước"""
    print("\n" + "=" * 80)
    print("CHẾ ĐỘ XEM TỪNG BƯỚC")
    print("=" * 80)
    
    initial_state = State(3, 3, 0, 0, 'left')
    problem = MissionariesCannibalsProblem(initial_state)
    
    # Chọn thuật toán
    print("\nChọn thuật toán tìm kiếm:")
    print("1. BFS (Breadth-First Search) - Đảm bảo tối ưu")
    print("2. DFS (Depth-First Search) - Nhanh, không đảm bảo tối ưu")
    print("3. A* Search - Tối ưu và hiệu quả")
    print("4. Greedy Best-First Search - Nhanh nhất")
    
    algo_choice = input("\nLựa chọn (1-4, mặc định 1): ").strip() or "1"
    
    algorithms = {
        "1": ("BFS", bfs_search),
        "2": ("DFS", dfs_search),
        "3": ("A*", lambda p: astar_search(p, heuristic)),
        "4": ("Greedy", lambda p: greedy_search(p, heuristic)),
    }
    
    algo_name, algo_func = algorithms.get(algo_choice, algorithms["1"])
    print(f"\nĐang tìm giải pháp bằng {algo_name}...")
    
    result = algo_func(problem)
    if not result:
        print("Không tìm thấy giải pháp!")
        return
    
    solution_path, nodes_expanded, nodes_generated = result
    print(f"✓ Tìm thấy giải pháp với {len(solution_path)} bước!")
    print(f"  (Đã mở rộng {nodes_expanded} nút, sinh ra {nodes_generated} nút)")
    
    print(f"\nTìm thấy giải pháp với {len(solution_path)} bước!")
    print("\nChọn chế độ hiển thị:")
    print("1. Tự động phát (auto-play)")
    print("2. Từng bước (nhấn Enter để tiếp tục)")
    
    choice = input("\nLựa chọn (1/2): ").strip()
    
    print("\nChọn kiểu hiển thị:")
    print("1. Dùng emoji (👨👹⛵) - đẹp hơn nhưng có thể không hiển thị trên một số terminal")
    print("2. Dùng ký tự ASCII (M, C, B) - hiển thị tốt trên mọi terminal")
    
    emoji_choice = input("\nLựa chọn (1/2, mặc định 1): ").strip() or "1"
    use_emoji = emoji_choice == "1"
    
    if choice == "2":
        visualize_solution(problem, solution_path, delay=0, auto_play=False, use_emoji=use_emoji)
    else:
        delay = float(input("\nNhập thời gian delay giữa các bước (giây, mặc định 1.5): ") or "1.5")
        visualize_solution(problem, solution_path, delay=delay, auto_play=True, use_emoji=use_emoji)


def show_initial_state():
    """Hiển thị trạng thái ban đầu"""
    initial_state = State(3, 3, 0, 0, 'left')
    clear_screen()
    print("\n" + "=" * 80)
    print("TRẠNG THÁI BAN ĐẦU CỦA BÀI TOÁN")
    print("=" * 80)
    
    print("\nChọn kiểu hiển thị:")
    print("1. Dùng emoji (👨👹⛵)")
    print("2. Dùng ký tự ASCII (M, C, B)")
    emoji_choice = input("\nLựa chọn (1/2, mặc định 1): ").strip() or "1"
    use_emoji = emoji_choice == "1"
    
    clear_screen()
    draw_state(initial_state, step_num=0, action="Trạng thái ban đầu", use_emoji=use_emoji)
    print("\nMục tiêu: Di chuyển tất cả sang bên phải an toàn!")
    print("Ràng buộc: Ở mỗi bên, số kẻ ăn thịt không được nhiều hơn số nhà truyền giáo")
    print("=" * 80)


def main():
    """Hàm chính"""
    while True:
        clear_screen()
        print("\n" + "=" * 80)
        print("VISUALIZER - BÀI TOÁN MISSIONARIES AND CANNIBALS")
        print("=" * 80)
        print("\nChọn chức năng:")
        print("1. Xem trạng thái ban đầu")
        print("2. Xem giải pháp (tự động hoặc từng bước)")
        print("3. Thoát")
        
        choice = input("\nLựa chọn (1-3): ").strip()
        
        if choice == "1":
            show_initial_state()
            input("\nNhấn Enter để quay lại menu...")
        
        elif choice == "2":
            interactive_mode()
            input("\nNhấn Enter để quay lại menu...")
        
        elif choice == "3":
            print("\nCảm ơn bạn đã sử dụng!")
            break
        
        else:
            print("\nLựa chọn không hợp lệ!")
            time.sleep(1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nĐã dừng chương trình.")
    except Exception as e:
        print(f"\nLỗi: {e}")
        import traceback
        traceback.print_exc()

