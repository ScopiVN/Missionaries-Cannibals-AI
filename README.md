# Bài toán Missionaries and Cannibals (Nhà truyền giáo và Kẻ ăn thịt người)

## Mô tả bài toán

Có 3 nhà truyền giáo và 3 kẻ ăn thịt người cần qua sông bằng một chiếc thuyền. Thuyền chỉ chở được tối đa 2 người mỗi lần.

**Ràng buộc:** Ở bất kỳ bên nào của sông, nếu số kẻ ăn thịt người nhiều hơn số nhà truyền giáo (và có ít nhất 1 nhà truyền giáo), thì nhà truyền giáo sẽ bị ăn thịt.

**Mục tiêu:** Tìm cách để tất cả 6 người đều qua sông an toàn.

## Các thành phần của bài toán

### 1. Không gian trạng thái
- **Trạng thái:** Được biểu diễn bởi:
  - Số nhà truyền giáo bên trái (m_left)
  - Số kẻ ăn thịt người bên trái (c_left)
  - Số nhà truyền giáo bên phải (m_right)
  - Số kẻ ăn thịt người bên phải (c_right)
  - Vị trí thuyền ('left' hoặc 'right')

- **Trạng thái ban đầu:** (3, 3, 0, 0, 'left')
- **Trạng thái đích:** (0, 0, 3, 3, 'right')

### 2. Toán tử (Actions)
Các cách di chuyển có thể:
- (1, 0): 1 nhà truyền giáo
- (2, 0): 2 nhà truyền giáo
- (0, 1): 1 kẻ ăn thịt người
- (0, 2): 2 kẻ ăn thịt người
- (1, 1): 1 nhà truyền giáo và 1 kẻ ăn thịt người

### 3. Hàm kiểm tra tính hợp lệ
Một trạng thái hợp lệ khi:
- Tất cả số lượng không âm
- Ở mỗi bên, nếu có nhà truyền giáo thì số kẻ ăn thịt người không được nhiều hơn

## Hàm Heuristic

### Heuristic
```
h(n) = số người còn lại ở bên trái = m_left + c_left
```
- **Ưu điểm:** Đơn giản, dễ tính toán, luôn admissible
- **Phù hợp:** Với bài toán này, heuristic đơn giản đã đủ hiệu quả

## Các thuật toán đã triển khai

### Tìm kiếm mù (Blind Search)
1. **BFS (Breadth-First Search)**
   - Tìm kiếm theo chiều rộng
   - Đảm bảo tìm được giải pháp ngắn nhất
   - Có thể mở rộng nhiều nút không cần thiết
   - ✅ Có trong visualizer

2. **DFS (Depth-First Search)**
   - Tìm kiếm theo chiều sâu
   - Có thể nhanh hơn nhưng không đảm bảo tối ưu
   - Có thể bị kẹt trong nhánh dài
   - ✅ Có trong visualizer

### Tìm kiếm có thông tin (Informed Search)
1. **A* Search**
   - Sử dụng hàm f(n) = g(n) + h(n)
   - g(n): chi phí từ trạng thái ban đầu đến n
   - h(n): ước tính chi phí từ n đến đích (số người còn lại ở bên trái)
   - Đảm bảo tối ưu với heuristic admissible
   - ✅ Có trong visualizer

2. **Greedy Best-First Search**
   - Chỉ dựa vào heuristic h(n)
   - Nhanh nhưng không đảm bảo tối ưu
   - Có thể bị lạc hướng
   - ✅ Có trong visualizer

## Cách sử dụng

### Chạy chương trình chính
```bash
python missionaries_cannibals.py
```

Chương trình sẽ:
- Chạy tất cả các thuật toán
- Hiển thị giải pháp tìm được
- So sánh hiệu quả giữa các thuật toán

### Chạy phân tích chi tiết
```bash
python analysis.py
```

Chương trình sẽ:
- Phân tích chi tiết hiệu quả
- So sánh tìm kiếm mù vs có thông tin
- Vẽ biểu đồ so sánh (nếu có matplotlib)

### Xem visualizer (Trình diễn trực quan)
```bash
python visualizer.py
```

**Tính năng:**
- Hiển thị trạng thái ban đầu một cách trực quan với ASCII art
- Trình diễn từng bước di chuyển từng bước một
- **Chọn thuật toán tìm kiếm:** BFS, DFS, A* (2 loại heuristic), Greedy
- **Chế độ hiển thị:**
  - Tự động phát (auto-play) với delay tùy chỉnh
  - Từng bước (nhấn Enter để tiếp tục)
- **Kiểu hiển thị:**
  - Emoji (👨👹⛵) - đẹp hơn nhưng có thể không hiển thị trên một số terminal
  - Ký tự ASCII (M, C, B) - hiển thị tốt trên mọi terminal
- Hiển thị số nút đã mở rộng và sinh ra
- Cảnh báo khi vi phạm ràng buộc an toàn

**Hoặc chạy demo nhanh (tự động, không cần input):**
```bash
python demo_visualizer.py
```

Demo sẽ tự động chạy với BFS và hiển thị 5 bước đầu tiên + bước cuối cùng.

## Kết quả mong đợi

Giải pháp tối ưu thường có **11 bước** di chuyển:
1. Di chuyển 2 kẻ ăn thịt người sang phải
2. Di chuyển 1 kẻ ăn thịt người về trái
3. Di chuyển 2 kẻ ăn thịt người sang phải
4. Di chuyển 1 kẻ ăn thịt người về trái
5. Di chuyển 2 nhà truyền giáo sang phải
6. Di chuyển 1 nhà truyền giáo và 1 kẻ ăn thịt người về trái
7. Di chuyển 2 nhà truyền giáo sang phải
8. Di chuyển 1 kẻ ăn thịt người về trái
9. Di chuyển 2 kẻ ăn thịt người sang phải
10. Di chuyển 1 kẻ ăn thịt người về trái
11. Di chuyển 2 kẻ ăn thịt người sang phải

## Đánh giá hiệu quả

### Cách tính điểm đánh giá

Điểm số được tính dựa trên **3 tiêu chí**:
1. **Nút mở rộng (E)**: Số nút đã được mở rộng trong quá trình tìm kiếm
2. **Nút sinh ra (G)**: Tổng số nút đã được sinh ra
3. **Thời gian (T)**: Thời gian thực thi (giây)

**Cách tính:**
- Mỗi thuật toán được xếp hạng từ 1 đến N (N = số thuật toán) theo từng tiêu chí
- Hạng 1 = tốt nhất (ít nút nhất/nhanh nhất), hạng cao hơn = kém hơn
- **Điểm tổng = E + G + T** (tối đa = N × 3)
- **Điểm càng thấp = thuật toán càng tốt**

**Ví dụ:** Với 4 thuật toán, điểm tối đa là 12 (4×3). Thuật toán tốt nhất có điểm 3 (1+1+1).

### Xếp hạng các thuật toán (theo kết quả thực tế)

Dựa trên kết quả chạy thử nghiệm:

1. **🏆 DFS (Tốt nhất)** - Điểm: 3/12
   - Nút mở rộng: 12 (ít nhất)
   - Nút sinh ra: 26 (ít nhất)
   - Thời gian: Rất nhanh
   - ⚠️ Không đảm bảo tối ưu (may mắn tìm được giải pháp tối ưu)

2. **🥈 A* Search** - Điểm: 8/12
   - Nút mở rộng: 14 (hạng 2)
   - Nút sinh ra: 29 (hạng 2)
   - Thời gian: 0.000545s (hạng 4)
   - ✅ Đảm bảo tối ưu
   - ✅ Cân bằng giữa tối ưu và hiệu quả

3. **🥉 Greedy Best-First Search** - Điểm: 8/12
   - Nút mở rộng: 14 (hạng 3)
   - Nút sinh ra: 29 (hạng 3)
   - Thời gian: 0.000042s (hạng 2)
   - ⚠️ Không đảm bảo tối ưu

4. **BFS** - Điểm: 11/12
   - Nút mở rộng: 15
   - Nút sinh ra: 31
   - ✅ Đảm bảo tối ưu và hoàn chỉnh
   - ⚠️ Tốn nhiều bộ nhớ và thời gian hơn

### So sánh tìm kiếm mù vs có thông tin

**Tìm kiếm mù (BFS, DFS):**
- Mở rộng nhiều nút không liên quan
- Không có hướng dẫn về mục tiêu
- BFS đảm bảo tối ưu nhưng tốn kém
- DFS có thể nhanh nhưng không đảm bảo tối ưu

**Tìm kiếm có thông tin (A*, Greedy):**
- Sử dụng heuristic để hướng dẫn tìm kiếm
- A* đảm bảo tối ưu với heuristic admissible
- Greedy nhanh nhưng không đảm bảo tối ưu

### Kết luận và Khuyến nghị

**Cho bài toán nhỏ này (3 người mỗi loại):**
- ✅ **Nên dùng DFS** nếu chỉ cần giải pháp nhanh
- ✅ **Nên dùng A*** nếu cần đảm bảo tối ưu

**Cho bài toán lớn hơn:**
- ✅ **Nên dùng A*** - cân bằng tốt nhất giữa tối ưu và hiệu quả
- ✅ **Dùng BFS** nếu cần đảm bảo hoàn chỉnh và tối ưu
- ⚠️ **Tránh DFS** vì có thể bị kẹt trong nhánh dài
- ⚠️ **Tránh Greedy** vì có thể không tối ưu

**Lưu ý:** Với bài toán nhỏ này, DFS may mắn tìm được giải pháp tối ưu. Với bài toán lớn hơn, A* thường là lựa chọn tốt nhất.

## Cấu trúc dự án

```
NhapmonAi/
├── missionaries_cannibals.py  # File chính: các thuật toán tìm kiếm
├── analysis.py                  # Phân tích và so sánh các thuật toán
├── visualizer.py                # Visualizer tương tác với menu
├── demo_visualizer.py           # Demo tự động không cần input
├── README.md                    # Hướng dẫn sử dụng
└── THANH_PHAN_VA_HEURISTIC.md   # Tài liệu về thành phần và heuristic
```

## Yêu cầu

- Python 3.6+
- matplotlib (tùy chọn, cho biểu đồ): `pip install matplotlib`

## Tác giả

Giải pháp cho bài toán Missionaries and Cannibals sử dụng các kỹ thuật tìm kiếm trong AI.

