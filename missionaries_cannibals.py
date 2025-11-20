"""
Bài toán Missionaries and Cannibals (Nhà truyền giáo và Kẻ ăn thịt người)
Giải quyết bài toán bằng các thuật toán tìm kiếm mù và có thông tin
"""

import sys
import io
import os

# Fix encoding for Windows console
if sys.platform == 'win32':
    try:
        # Try to set UTF-8 encoding
        if hasattr(sys.stdout, 'reconfigure'):
            sys.stdout.reconfigure(encoding='utf-8')
            sys.stderr.reconfigure(encoding='utf-8')
        else:
            # Fallback for older Python versions
            sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
            sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')
    except:
        pass

from collections import deque
from typing import List, Tuple, Optional, Set
import time


class State:
    """Biểu diễn trạng thái của bài toán"""
    
    def __init__(self, missionaries_left: int, cannibals_left: int, 
                 missionaries_right: int, cannibals_right: int, boat_side: str):
        """
        Args:
            missionaries_left: Số nhà truyền giáo bên trái
            cannibals_left: Số kẻ ăn thịt người bên trái
            missionaries_right: Số nhà truyền giáo bên phải
            cannibals_right: Số kẻ ăn thịt người bên phải
            boat_side: Vị trí thuyền ('left' hoặc 'right')
        """
        self.m_left = missionaries_left
        self.c_left = cannibals_left
        self.m_right = missionaries_right
        self.c_right = cannibals_right
        self.boat_side = boat_side
        
    def __eq__(self, other):
        if not isinstance(other, State):
            return False
        return (self.m_left == other.m_left and 
                self.c_left == other.c_left and
                self.m_right == other.m_right and
                self.c_right == other.c_right and
                self.boat_side == other.boat_side)
    
    def __hash__(self):
        return hash((self.m_left, self.c_left, self.m_right, 
                    self.c_right, self.boat_side))
    
    def __str__(self):
        return f"Left: M={self.m_left}, C={self.c_left} | " \
               f"Right: M={self.m_right}, C={self.c_right} | " \
               f"Boat: {self.boat_side}"
    
    def is_valid(self) -> bool:
        """Kiểm tra trạng thái có hợp lệ không"""
        # Kiểm tra số lượng không âm
        if (self.m_left < 0 or self.c_left < 0 or 
            self.m_right < 0 or self.c_right < 0):
            return False
        
        # Kiểm tra ràng buộc: không được có nhiều kẻ ăn thịt hơn nhà truyền giáo
        # (trừ khi không có nhà truyền giáo nào)
        if self.m_left > 0 and self.c_left > self.m_left:
            return False
        if self.m_right > 0 and self.c_right > self.m_right:
            return False
        
        return True
    
    def is_goal(self) -> bool:
        """Kiểm tra có phải trạng thái đích không"""
        return (self.m_left == 0 and self.c_left == 0 and 
                self.m_right == 3 and self.c_right == 3)


class MissionariesCannibalsProblem:
    """Bài toán Missionaries and Cannibals"""
    
    def __init__(self, initial_state: State):
        self.initial_state = initial_state
        
    def get_successors(self, state: State) -> List[Tuple[State, str]]:
        """
        Tạo các trạng thái kế tiếp từ trạng thái hiện tại
        Returns: List of (next_state, action) tuples
        """
        successors = []
        
        # Các cách di chuyển có thể: (m, c) - số nhà truyền giáo và kẻ ăn thịt trên thuyền
        moves = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]
        
        if state.boat_side == 'left':
            # Thuyền ở bên trái, di chuyển sang phải
            for m_move, c_move in moves:
                if state.m_left >= m_move and state.c_left >= c_move:
                    new_state = State(
                        state.m_left - m_move,
                        state.c_left - c_move,
                        state.m_right + m_move,
                        state.c_right + c_move,
                        'right'
                    )
                    if new_state.is_valid():
                        action = f"Move {m_move}M, {c_move}C from left to right"
                        successors.append((new_state, action))
        else:
            # Thuyền ở bên phải, di chuyển sang trái
            for m_move, c_move in moves:
                if state.m_right >= m_move and state.c_right >= c_move:
                    new_state = State(
                        state.m_left + m_move,
                        state.c_left + c_move,
                        state.m_right - m_move,
                        state.c_right - c_move,
                        'left'
                    )
                    if new_state.is_valid():
                        action = f"Move {m_move}M, {c_move}C from right to left"
                        successors.append((new_state, action))
        
        return successors


def heuristic(state: State) -> int:
    """
    Hàm heuristic: ước tính chi phí từ trạng thái hiện tại đến trạng thái đích
    Heuristic: số người còn lại ở bên trái (cần di chuyển)
    """
    return state.m_left + state.c_left




# ==================== TÌM KIẾM MÙ ====================

def bfs_search(problem: MissionariesCannibalsProblem) -> Optional[Tuple[List[str], int, int]]:
    """
    Tìm kiếm theo chiều rộng (BFS)
    Returns: (solution_path, nodes_expanded, nodes_generated) hoặc None
    """
    frontier = deque([(problem.initial_state, [])])
    explored = set()
    nodes_expanded = 0
    nodes_generated = 1
    
    while frontier:
        current_state, path = frontier.popleft()
        
        if current_state in explored:
            continue
        
        explored.add(current_state)
        nodes_expanded += 1
        
        if current_state.is_goal():
            return (path, nodes_expanded, nodes_generated)
        
        for next_state, action in problem.get_successors(current_state):
            nodes_generated += 1
            if next_state not in explored:
                new_path = path + [action]
                frontier.append((next_state, new_path))
    
    return None


def dfs_search(problem: MissionariesCannibalsProblem, max_depth: int = 50) -> Optional[Tuple[List[str], int, int]]:
    """
    Tìm kiếm theo chiều sâu (DFS)
    Returns: (solution_path, nodes_expanded, nodes_generated) hoặc None
    """
    frontier = [(problem.initial_state, [])]
    explored = set()
    nodes_expanded = 0
    nodes_generated = 1
    
    while frontier:
        current_state, path = frontier.pop()
        
        if len(path) > max_depth:
            continue
        
        if current_state in explored:
            continue
        
        explored.add(current_state)
        nodes_expanded += 1
        
        if current_state.is_goal():
            return (path, nodes_expanded, nodes_generated)
        
        for next_state, action in problem.get_successors(current_state):
            nodes_generated += 1
            if next_state not in explored:
                new_path = path + [action]
                frontier.append((next_state, new_path))
    
    return None


# ==================== TÌM KIẾM CÓ THÔNG TIN ====================

def astar_search(problem: MissionariesCannibalsProblem, 
                 heuristic_func=heuristic) -> Optional[Tuple[List[str], int, int]]:
    """
    Tìm kiếm A* với heuristic
    Returns: (solution_path, nodes_expanded, nodes_generated) hoặc None
    """
    from heapq import heappush, heappop
    
    # (f_cost, tie_breaker, g_cost, state, path)
    # Tie-breaker để tránh lỗi so sánh State objects
    tie_breaker = 0
    frontier = [(heuristic_func(problem.initial_state), tie_breaker, 0, problem.initial_state, [])]
    explored = set()
    nodes_expanded = 0
    nodes_generated = 1
    
    while frontier:
        f_cost, _, g_cost, current_state, path = heappop(frontier)
        
        if current_state in explored:
            continue
        
        explored.add(current_state)
        nodes_expanded += 1
        
        if current_state.is_goal():
            return (path, nodes_expanded, nodes_generated)
        
        for next_state, action in problem.get_successors(current_state):
            nodes_generated += 1
            if next_state not in explored:
                tie_breaker += 1
                new_g_cost = g_cost + 1
                new_f_cost = new_g_cost + heuristic_func(next_state)
                new_path = path + [action]
                heappush(frontier, (new_f_cost, tie_breaker, new_g_cost, next_state, new_path))
    
    return None


def greedy_search(problem: MissionariesCannibalsProblem,
                  heuristic_func=heuristic) -> Optional[Tuple[List[str], int, int]]:
    """
    Tìm kiếm tham lam (Greedy Best-First Search)
    Returns: (solution_path, nodes_expanded, nodes_generated) hoặc None
    """
    from heapq import heappush, heappop
    
    # (h_cost, tie_breaker, state, path)
    # Tie-breaker để tránh lỗi so sánh State objects
    tie_breaker = 0
    frontier = [(heuristic_func(problem.initial_state), tie_breaker, problem.initial_state, [])]
    explored = set()
    nodes_expanded = 0
    nodes_generated = 1
    
    while frontier:
        h_cost, _, current_state, path = heappop(frontier)
        
        if current_state in explored:
            continue
        
        explored.add(current_state)
        nodes_expanded += 1
        
        if current_state.is_goal():
            return (path, nodes_expanded, nodes_generated)
        
        for next_state, action in problem.get_successors(current_state):
            nodes_generated += 1
            if next_state not in explored:
                tie_breaker += 1
                new_h_cost = heuristic_func(next_state)
                new_path = path + [action]
                heappush(frontier, (new_h_cost, tie_breaker, next_state, new_path))
    
    return None


# ==================== HÀM CHÍNH ====================

def main():
    """Hàm chính để chạy và so sánh các thuật toán"""
    
    # Trạng thái ban đầu: tất cả ở bên trái
    initial_state = State(3, 3, 0, 0, 'left')
    problem = MissionariesCannibalsProblem(initial_state)
    
    print("=" * 70)
    print("BÀI TOÁN MISSIONARIES AND CANNIBALS")
    print("=" * 70)
    print(f"Trạng thái ban đầu: {initial_state}")
    print(f"Trạng thái đích: Tất cả ở bên phải (M=0, C=0 | M=3, C=3)")
    print()
    
    algorithms = [
        ("BFS (Tìm kiếm theo chiều rộng)", bfs_search),
        ("DFS (Tìm kiếm theo chiều sâu)", dfs_search),
        ("A* Search", lambda p: astar_search(p, heuristic)),
        ("Greedy Best-First Search", lambda p: greedy_search(p, heuristic)),
    ]
    
    results = []
    
    for name, algorithm in algorithms:
        print(f"\n{'=' * 70}")
        print(f"Đang chạy: {name}")
        print('=' * 70)
        
        start_time = time.time()
        result = algorithm(problem)
        end_time = time.time()
        
        if result:
            solution_path, nodes_expanded, nodes_generated = result
            execution_time = end_time - start_time
            
            print(f"✓ Tìm thấy giải pháp!")
            print(f"  - Số bước: {len(solution_path)}")
            print(f"  - Số nút đã mở rộng: {nodes_expanded}")
            print(f"  - Số nút đã sinh ra: {nodes_generated}")
            print(f"  - Thời gian thực thi: {execution_time:.6f} giây")
            print(f"\n  Các bước giải:")
            for i, step in enumerate(solution_path, 1):
                print(f"    {i}. {step}")
            
            results.append({
                'name': name,
                'found': True,
                'steps': len(solution_path),
                'nodes_expanded': nodes_expanded,
                'nodes_generated': nodes_generated,
                'time': execution_time
            })
        else:
            print("✗ Không tìm thấy giải pháp!")
            results.append({
                'name': name,
                'found': False
            })
    
    # Bảng so sánh
    print(f"\n{'=' * 70}")
    print("BẢNG SO SÁNH CÁC THUẬT TOÁN")
    print('=' * 70)
    print(f"{'Thuật toán':<35} {'Số bước':<10} {'Nút mở rộng':<15} {'Nút sinh ra':<15} {'Thời gian (s)':<15}")
    print("-" * 70)
    
    for r in results:
        if r['found']:
            print(f"{r['name']:<35} {r['steps']:<10} {r['nodes_expanded']:<15} "
                  f"{r['nodes_generated']:<15} {r['time']:<15.6f}")
        else:
            print(f"{r['name']:<35} {'N/A':<10} {'N/A':<15} {'N/A':<15} {'N/A':<15}")


if __name__ == "__main__":
    main()

