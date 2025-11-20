"""
Phân tích chi tiết và so sánh các thuật toán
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

from missionaries_cannibals import *

try:
    import matplotlib.pyplot as plt
    import numpy as np
    HAS_MATPLOTLIB = True
except ImportError:
    HAS_MATPLOTLIB = False


def detailed_analysis():
    """Phân tích chi tiết hiệu quả của các thuật toán"""
    
    initial_state = State(3, 3, 0, 0, 'left')
    problem = MissionariesCannibalsProblem(initial_state)
    
    print("=" * 80)
    print("PHÂN TÍCH CHI TIẾT CÁC THUẬT TOÁN")
    print("=" * 80)
    
    # Thu thập dữ liệu
    algorithms_data = {
        "BFS": bfs_search,
        "DFS": dfs_search,
        "A*": lambda p: astar_search(p, heuristic),
        "Greedy": lambda p: greedy_search(p, heuristic),
    }
    
    results = {}
    
    for name, algo in algorithms_data.items():
        import time
        start = time.time()
        result = algo(problem)
        elapsed = time.time() - start
        
        if result:
            path, expanded, generated = result
            results[name] = {
                'steps': len(path),
                'expanded': expanded,
                'generated': generated,
                'time': elapsed,
                'path': path
            }
    
    # In bảng so sánh
    print("\n1. BẢNG SO SÁNH CHI TIẾT:")
    print("-" * 80)
    print(f"{'Thuật toán':<30} {'Số bước':<12} {'Nút mở rộng':<15} {'Nút sinh ra':<15} {'Thời gian (s)':<15}")
    print("-" * 80)
    
    for name, data in results.items():
        print(f"{name:<30} {data['steps']:<12} {data['expanded']:<15} "
              f"{data['generated']:<15} {data['time']:<15.6f}")
    
    # Phân tích hiệu quả
    print("\n2. PHÂN TÍCH HIỆU QUẢ:")
    print("-" * 80)
    
    # Tìm thuật toán tốt nhất theo từng tiêu chí
    best_steps = min(results.items(), key=lambda x: x[1]['steps'])
    best_expanded = min(results.items(), key=lambda x: x[1]['expanded'])
    best_generated = min(results.items(), key=lambda x: x[1]['generated'])
    best_time = min(results.items(), key=lambda x: x[1]['time'])
    
    print(f"✓ Số bước ít nhất: {best_steps[0]} ({best_steps[1]['steps']} bước)")
    print(f"✓ Nút mở rộng ít nhất: {best_expanded[0]} ({best_expanded[1]['expanded']} nút)")
    print(f"✓ Nút sinh ra ít nhất: {best_generated[0]} ({best_generated[1]['generated']} nút)")
    print(f"✓ Thời gian nhanh nhất: {best_time[0]} ({best_time[1]['time']:.6f} giây)")
    
    # So sánh tìm kiếm mù vs có thông tin
    print("\n3. SO SÁNH TÌM KIẾM MÙ VS CÓ THÔNG TIN:")
    print("-" * 80)
    
    blind_algorithms = ['BFS', 'DFS']
    informed_algorithms = ['A*', 'Greedy']
    
    # Calculate averages manually if numpy not available
    if HAS_MATPLOTLIB:
        avg_blind_expanded = np.mean([results[a]['expanded'] for a in blind_algorithms if a in results])
        avg_informed_expanded = np.mean([results[a]['expanded'] for a in informed_algorithms if a in results])
        avg_blind_generated = np.mean([results[a]['generated'] for a in blind_algorithms if a in results])
        avg_informed_generated = np.mean([results[a]['generated'] for a in informed_algorithms if a in results])
    else:
        blind_expanded = [results[a]['expanded'] for a in blind_algorithms if a in results]
        informed_expanded = [results[a]['expanded'] for a in informed_algorithms if a in results]
        blind_generated = [results[a]['generated'] for a in blind_algorithms if a in results]
        informed_generated = [results[a]['generated'] for a in informed_algorithms if a in results]
        avg_blind_expanded = sum(blind_expanded) / len(blind_expanded) if blind_expanded else 0
        avg_informed_expanded = sum(informed_expanded) / len(informed_expanded) if informed_expanded else 0
        avg_blind_generated = sum(blind_generated) / len(blind_generated) if blind_generated else 0
        avg_informed_generated = sum(informed_generated) / len(informed_generated) if informed_generated else 0
    
    print(f"Tìm kiếm mù (BFS, DFS):")
    print(f"  - Trung bình nút mở rộng: {avg_blind_expanded:.1f}")
    print(f"  - Trung bình nút sinh ra: {avg_blind_generated:.1f}")
    
    print(f"\nTìm kiếm có thông tin (A*, Greedy):")
    print(f"  - Trung bình nút mở rộng: {avg_informed_expanded:.1f}")
    print(f"  - Trung bình nút sinh ra: {avg_informed_generated:.1f}")
    
    improvement_expanded = ((avg_blind_expanded - avg_informed_expanded) / avg_blind_expanded) * 100
    improvement_generated = ((avg_blind_generated - avg_informed_generated) / avg_blind_generated) * 100
    
    print(f"\nCải thiện:")
    print(f"  - Nút mở rộng: {improvement_expanded:.1f}%")
    print(f"  - Nút sinh ra: {improvement_generated:.1f}%")
    
    # Giải thích heuristic
    print("\n4. GIẢI THÍCH HEURISTIC:")
    print("-" * 80)
    print("Heuristic được sử dụng: h(n) = số người còn lại ở bên trái")
    print("  - Đơn giản, dễ tính toán")
    print("  - Luôn admissible (không bao giờ đánh giá quá cao)")
    print("  - Phù hợp với bài toán này")
    
    # Đánh giá tổng thể
    print("\n5. ĐÁNH GIÁ TỔNG THỂ CÁC THUẬT TOÁN:")
    print("=" * 80)
    evaluate_algorithms(results)
    
    return results


def evaluate_algorithms(results):
    """Đánh giá và xếp hạng các thuật toán"""
    
    # Tính điểm cho mỗi thuật toán (điểm càng thấp càng tốt)
    # Điểm = tổng các thứ hạng theo từng tiêu chí
    # 
    # Cách tính điểm:
    # 1. Xếp hạng từng thuật toán theo 3 tiêu chí:
    #    - Số nút mở rộng (expanded): ít nhất = hạng 1, nhiều nhất = hạng cuối
    #    - Số nút sinh ra (generated): ít nhất = hạng 1, nhiều nhất = hạng cuối
    #    - Thời gian thực thi (time): nhanh nhất = hạng 1, chậm nhất = hạng cuối
    # 2. Điểm tổng = expanded_rank + generated_rank + time_rank
    # 3. Điểm càng thấp = thuật toán càng tốt
    
    algorithms = list(results.keys())
    num_algorithms = len(algorithms)
    max_score = num_algorithms * 3  # Tối đa: mỗi tiêu chí = số thuật toán
    
    # Sắp xếp theo từng tiêu chí
    sorted_by_expanded = sorted(results.items(), key=lambda x: x[1]['expanded'])
    sorted_by_generated = sorted(results.items(), key=lambda x: x[1]['generated'])
    sorted_by_time = sorted(results.items(), key=lambda x: x[1]['time'])
    
    # Tính điểm (rank)
    scores = {}
    for algo in algorithms:
        scores[algo] = {
            'expanded_rank': next(i for i, (name, _) in enumerate(sorted_by_expanded, 1) if name == algo),
            'generated_rank': next(i for i, (name, _) in enumerate(sorted_by_generated, 1) if name == algo),
            'time_rank': next(i for i, (name, _) in enumerate(sorted_by_time, 1) if name == algo),
        }
        scores[algo]['total_score'] = scores[algo]['expanded_rank'] + scores[algo]['generated_rank'] + scores[algo]['time_rank']
    
    # Sắp xếp theo tổng điểm
    ranked = sorted(scores.items(), key=lambda x: x[1]['total_score'])
    
    print("\n📊 XẾP HẠNG CÁC THUẬT TOÁN:")
    print("-" * 80)
    print("Cách tính điểm:")
    print("  • Mỗi thuật toán được xếp hạng theo 3 tiêu chí: Nút mở rộng (E), Nút sinh ra (G), Thời gian (T)")
    print("  • Hạng 1 = tốt nhất, hạng cao hơn = kém hơn")
    print(f"  • Điểm tổng = E + G + T (tối đa {max_score}, điểm càng thấp càng tốt)")
    print("-" * 80)
    print(f"{'Hạng':<6} {'Thuật toán':<30} {'Điểm tổng':<12} {'Chi tiết điểm (E:G:T)':<30}")
    print("-" * 80)
    
    for rank, (algo, score_data) in enumerate(ranked, 1):
        detail = f"E:{score_data['expanded_rank']} G:{score_data['generated_rank']} T:{score_data['time_rank']}"
        print(f"{rank:<6} {algo:<30} {score_data['total_score']:<12} {detail:<30}")
    
    # Đánh giá chi tiết
    best_algo = ranked[0][0]
    worst_algo = ranked[-1][0]
    
    print(f"\n🏆 THUẬT TOÁN TỐT NHẤT: {best_algo}")
    print("-" * 80)
    best_data = results[best_algo]
    print(f"  • Số bước: {best_data['steps']}")
    print(f"  • Nút mở rộng: {best_data['expanded']} (thứ {scores[best_algo]['expanded_rank']})")
    print(f"  • Nút sinh ra: {best_data['generated']} (thứ {scores[best_algo]['generated_rank']})")
    print(f"  • Thời gian: {best_data['time']:.6f}s (thứ {scores[best_algo]['time_rank']})")
    print(f"  • Điểm tổng: {scores[best_algo]['total_score']}/{max_score}")
    
    # Phân tích ưu nhược điểm của thuật toán tốt nhất
    if best_algo == "DFS":
        print(f"\n  Ưu điểm:")
        print(f"    ✓ Mở rộng ít nút nhất ({best_data['expanded']} nút)")
        print(f"    ✓ Sinh ra ít nút nhất ({best_data['generated']} nút)")
        print(f"    ✓ Thời gian nhanh")
        print(f"  Nhược điểm:")
        print(f"    ✗ Không đảm bảo tối ưu (may mắn tìm được giải pháp tối ưu)")
        print(f"    ✗ Có thể bị kẹt trong nhánh dài với bài toán lớn hơn")
    elif best_algo == "BFS":
        print(f"\n  Ưu điểm:")
        print(f"    ✓ Đảm bảo tìm được giải pháp ngắn nhất")
        print(f"    ✓ Hoàn chỉnh (luôn tìm được giải pháp nếu có)")
        print(f"  Nhược điểm:")
        print(f"    ✗ Mở rộng nhiều nút hơn ({best_data['expanded']} nút)")
        print(f"    ✗ Tốn bộ nhớ (lưu nhiều nút trong frontier)")
    elif "A*" in best_algo:
        print(f"\n  Ưu điểm:")
        print(f"    ✓ Đảm bảo tối ưu (với heuristic admissible)")
        print(f"    ✓ Hiệu quả hơn BFS nhờ heuristic")
        print(f"    ✓ Cân bằng giữa tối ưu và hiệu quả")
        print(f"  Nhược điểm:")
        print(f"    ✗ Cần tính toán heuristic (tốn thời gian nhỏ)")
    elif best_algo == "Greedy":
        print(f"\n  Ưu điểm:")
        print(f"    ✓ Rất nhanh")
        print(f"    ✓ Mở rộng ít nút")
        print(f"  Nhược điểm:")
        print(f"    ✗ Không đảm bảo tối ưu")
        print(f"    ✗ Có thể bị lạc hướng")
    
    print(f"\n⚠️  THUẬT TOÁN TỆ NHẤT: {worst_algo}")
    print("-" * 80)
    worst_data = results[worst_algo]
    print(f"  • Số bước: {worst_data['steps']}")
    print(f"  • Nút mở rộng: {worst_data['expanded']} (thứ {scores[worst_algo]['expanded_rank']})")
    print(f"  • Nút sinh ra: {worst_data['generated']} (thứ {scores[worst_algo]['generated_rank']})")
    print(f"  • Thời gian: {worst_data['time']:.6f}s (thứ {scores[worst_algo]['time_rank']})")
    print(f"  • Điểm tổng: {scores[worst_algo]['total_score']}/{max_score}")
    
    # Phân tích tại sao tệ nhất
    if worst_algo == "BFS":
        print(f"\n  Lý do:")
        print(f"    • Mở rộng nhiều nút không cần thiết")
        print(f"    • Tốn bộ nhớ và thời gian hơn")
        print(f"    • Tuy nhiên vẫn đảm bảo tối ưu")
    
    # So sánh tốt nhất vs tệ nhất
    print(f"\n📈 SO SÁNH TỐT NHẤT VS TỆ NHẤT:")
    print("-" * 80)
    improvement_expanded = ((worst_data['expanded'] - best_data['expanded']) / worst_data['expanded']) * 100
    improvement_generated = ((worst_data['generated'] - best_data['generated']) / worst_data['generated']) * 100
    improvement_time = ((worst_data['time'] - best_data['time']) / worst_data['time']) * 100
    
    print(f"  Nút mở rộng: {best_algo} tốt hơn {worst_algo} {improvement_expanded:.1f}%")
    print(f"  Nút sinh ra: {best_algo} tốt hơn {worst_algo} {improvement_generated:.1f}%")
    print(f"  Thời gian: {best_algo} nhanh hơn {worst_algo} {improvement_time:.1f}%")
    
    # Khuyến nghị
    print(f"\n💡 KHUYẾN NGHỊ:")
    print("-" * 80)
    print(f"  • Cho bài toán nhỏ này: Sử dụng {best_algo}")
    print(f"  • Cho bài toán lớn hơn: Nên dùng A*")
    print(f"  • Khi cần đảm bảo tối ưu: Dùng BFS hoặc A*")
    print(f"  • Khi cần nhanh và chấp nhận không tối ưu: Dùng Greedy hoặc DFS")
    
    return ranked


def visualize_comparison(results):
    """Vẽ biểu đồ so sánh"""
    if not HAS_MATPLOTLIB:
        print("\n⚠ Không thể vẽ biểu đồ (matplotlib không có sẵn)")
        return
    
    names = list(results.keys())
    expanded = [results[n]['expanded'] for n in names]
    generated = [results[n]['generated'] for n in names]
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Biểu đồ nút mở rộng
    ax1.bar(names, expanded, color='skyblue')
    ax1.set_title('Số nút đã mở rộng', fontsize=14, fontweight='bold')
    ax1.set_ylabel('Số nút')
    ax1.tick_params(axis='x', rotation=45)
    ax1.grid(axis='y', alpha=0.3)
    
    # Biểu đồ nút sinh ra
    ax2.bar(names, generated, color='lightcoral')
    ax2.set_title('Số nút đã sinh ra', fontsize=14, fontweight='bold')
    ax2.set_ylabel('Số nút')
    ax2.tick_params(axis='x', rotation=45)
    ax2.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('comparison.png', dpi=150, bbox_inches='tight')
    print("\n✓ Đã lưu biểu đồ so sánh vào 'comparison.png'")


if __name__ == "__main__":
    results = detailed_analysis()
    visualize_comparison(results)

