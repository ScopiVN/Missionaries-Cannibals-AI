"""
Demo tự động visualizer - không cần input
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

from missionaries_cannibals import State, MissionariesCannibalsProblem, bfs_search, astar_search, heuristic
from visualizer import draw_state, clear_screen


def demo_quick(algorithm="BFS"):
    """Demo nhanh - hiển thị một vài bước"""
    initial_state = State(3, 3, 0, 0, 'left')
    problem = MissionariesCannibalsProblem(initial_state)
    
    # Chọn thuật toán
    algorithms = {
        "BFS": bfs_search,
        "A*": lambda p: astar_search(p, heuristic),
    }
    
    algo_func = algorithms.get(algorithm, bfs_search)
    
    print("\n" + "=" * 80)
    print("DEMO VISUALIZER - BÀI TOÁN MISSIONARIES AND CANNIBALS")
    print("=" * 80)
    print(f"\nĐang tìm giải pháp bằng {algorithm}...")
    
    result = algo_func(problem)
    if not result:
        print("Không tìm thấy giải pháp!")
        return
    
    solution_path, nodes_expanded, nodes_generated = result
    
    print(f"✓ Tìm thấy giải pháp với {len(solution_path)} bước!")
    print(f"  (Đã mở rộng {nodes_expanded} nút, sinh ra {nodes_generated} nút)")
    print("Hiển thị 5 bước đầu tiên...\n")
    time.sleep(2)
    
    current_state = initial_state
    
    # Hiển thị trạng thái ban đầu
    clear_screen()
    draw_state(current_state, step_num=0, action="Trạng thái ban đầu", use_emoji=False)
    time.sleep(2)
    
    # Hiển thị 5 bước đầu
    for step_num in range(1, min(6, len(solution_path) + 1)):
        clear_screen()
        
        # Tìm trạng thái tiếp theo
        successors = problem.get_successors(current_state)
        action = solution_path[step_num - 1]
        
        for next_state, next_action in successors:
            if next_action == action:
                current_state = next_state
                draw_state(current_state, step_num=step_num, action=action, use_emoji=False)
                time.sleep(2)
                break
    
    # Trạng thái cuối nếu có
    if len(solution_path) > 5:
        clear_screen()
        # Tìm trạng thái cuối
        for _ in range(5, len(solution_path)):
            successors = problem.get_successors(current_state)
            action = solution_path[_]
            for next_state, next_action in successors:
                if next_action == action:
                    current_state = next_state
                    break
        
        draw_state(current_state, step_num=len(solution_path), action="HOÀN THÀNH!", use_emoji=False)
        print("\nTẤT CẢ ĐÃ QUA SÔNG AN TOÀN!")
        print("=" * 80)
        time.sleep(2)


if __name__ == "__main__":
    try:
        # Có thể thay đổi "BFS" thành "A*" để dùng A*
        demo_quick(algorithm="BFS")
    except KeyboardInterrupt:
        print("\n\nĐã dừng chương trình.")
    except Exception as e:
        print(f"\nLỗi: {e}")
        import traceback
        traceback.print_exc()

