# Các Thành Phần của Bài Toán và Hàm Heuristic

## 1. Các Thành Phần của Bài Toán

### 1.1. Không gian trạng thái (State Space)

**Định nghĩa trạng thái:**
Một trạng thái được biểu diễn bởi bộ 5 giá trị:
- `m_left`: Số nhà truyền giáo ở bên trái sông
- `c_left`: Số kẻ ăn thịt người ở bên trái sông
- `m_right`: Số nhà truyền giáo ở bên phải sông
- `c_right`: Số kẻ ăn thịt người ở bên phải sông
- `boat_side`: Vị trí thuyền ('left' hoặc 'right')

**Ví dụ:**
- Trạng thái ban đầu: `State(3, 3, 0, 0, 'left')`
- Trạng thái đích: `State(0, 0, 3, 3, 'right')`

### 1.2. Trạng thái ban đầu và trạng thái đích

- **Trạng thái ban đầu:** Tất cả 3 nhà truyền giáo và 3 kẻ ăn thịt người ở bên trái, thuyền ở bên trái
- **Trạng thái đích:** Tất cả 6 người đã qua bên phải, thuyền ở bên phải

### 1.3. Toán tử (Operators/Actions)

Các hành động có thể thực hiện khi di chuyển thuyền:
- `(1, 0)`: Di chuyển 1 nhà truyền giáo
- `(2, 0)`: Di chuyển 2 nhà truyền giáo
- `(0, 1)`: Di chuyển 1 kẻ ăn thịt người
- `(0, 2)`: Di chuyển 2 kẻ ăn thịt người
- `(1, 1)`: Di chuyển 1 nhà truyền giáo và 1 kẻ ăn thịt người

**Ràng buộc:**
- Thuyền chỉ chở được tối đa 2 người mỗi lần
- Thuyền phải có ít nhất 1 người để di chuyển
- Số người trên thuyền không được vượt quá số người ở bên có thuyền

### 1.4. Hàm kiểm tra tính hợp lệ (Validity Check)

Một trạng thái được coi là hợp lệ nếu:

1. **Tất cả số lượng không âm:**
   ```
   m_left >= 0, c_left >= 0, m_right >= 0, c_right >= 0
   ```

2. **Ràng buộc an toàn:**
   - Ở bên trái: Nếu có nhà truyền giáo (m_left > 0), thì số kẻ ăn thịt người không được nhiều hơn
     ```
     Nếu m_left > 0 thì c_left <= m_left
     ```
   - Ở bên phải: Tương tự
     ```
     Nếu m_right > 0 thì c_right <= m_right
     ```

### 1.5. Hàm mục tiêu (Goal Test)

Trạng thái đích khi:
```
m_left == 0 AND c_left == 0 AND m_right == 3 AND c_right == 3
```

## 2. Hàm Heuristic

### 2.1. Heuristic được sử dụng

**Công thức:**
```
h(n) = m_left + c_left
```

**Ý nghĩa:**
- Đếm số người còn lại ở bên trái cần di chuyển
- Đơn giản, dễ tính toán
- Luôn **admissible** (không bao giờ đánh giá quá cao chi phí thực tế)

**Ví dụ:**
- Trạng thái `(3, 3, 0, 0, 'left')`: h = 3 + 3 = 6
- Trạng thái `(2, 2, 1, 1, 'right')`: h = 2 + 2 = 4
- Trạng thái `(0, 0, 3, 3, 'right')`: h = 0 + 0 = 0 (đích)

**Ưu điểm:**
- Tính toán nhanh O(1)
- Luôn admissible
- Dễ hiểu và triển khai
- Phù hợp với bài toán này

## 3. Tính chất của Heuristic

### 3.1. Admissible (Chấp nhận được)

Một heuristic được gọi là **admissible** nếu nó không bao giờ đánh giá quá cao chi phí thực tế từ trạng thái hiện tại đến trạng thái đích.

**Heuristic admissible:**
- h(n) = số người còn lại ≤ chi phí thực tế (vì cần ít nhất số lần di chuyển bằng số người)

### 3.2. Consistency (Nhất quán)

Một heuristic được gọi là **consistent** (monotonic) nếu:
```
h(n) ≤ cost(n, n') + h(n')
```
với n' là trạng thái kế tiếp từ n.

**Heuristic này:** Không nhất quán trong một số trường hợp

Tuy nhiên, A* vẫn đảm bảo tối ưu với heuristic admissible, dù không nhất quán.

## 4. Kết luận

### Các thành phần chính:
1. **State Space:** Biểu diễn trạng thái bằng 5 giá trị
2. **Operators:** 5 loại hành động di chuyển
3. **Validity:** Kiểm tra ràng buộc an toàn
4. **Goal Test:** Kiểm tra tất cả đã qua sông

### Heuristic phù hợp:
Heuristic h(n) = m_left + c_left phù hợp cho bài toán này vì:
- Dễ tính toán
- Luôn admissible
- Đủ tốt để hướng dẫn tìm kiếm
- Đơn giản, dễ hiểu và trình bày

### Khuyến nghị:
Với bài toán Missionaries and Cannibals cỡ nhỏ (3 người mỗi loại), heuristic đơn giản này đã đủ hiệu quả và dễ trình bày.

## 5. Visualizer và Công cụ Hỗ trợ

### Visualizer
Dự án bao gồm visualizer trực quan để xem từng bước giải pháp:
- **visualizer.py**: Chương trình tương tác với menu, cho phép chọn thuật toán
- **demo_visualizer.py**: Demo tự động, không cần input

### Các tính năng:
- Hiển thị trạng thái bằng ASCII art
- Hỗ trợ emoji và ký tự ASCII
- Chọn thuật toán tìm kiếm (BFS, DFS, A*, Greedy)
- Chế độ tự động hoặc từng bước
- Hiển thị cảnh báo khi vi phạm ràng buộc

### Sử dụng:
```bash
python visualizer.py      # Chế độ tương tác
python demo_visualizer.py # Demo tự động
```

