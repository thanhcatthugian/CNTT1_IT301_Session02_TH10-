# Phân tích và thiết kế: bảng xếp hạng Liên Quân

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem Top k bảng xếp hạng (top_fast) | Số lượng k người chơi | Danh sách k người chơi đứng đầu | Số lượng top phải là số nguyên dương hoặc Bảng xếp hạng trống" |
| 2. Tra cứu hạng người chơi (rank_fast) | Tên người chơi | Thứ hạng  và điểm số của người chơi đó | Không có người chơi  |
| 3. Tìm thông tin người chơi (find_player) | Tên người chơi  | Thông tin chi tiết của người chơi | "Không có người chơi <tên>"|
| 4. Cập nhật điểm sau trận đấu (apply_match) | Tên người chơi, Điểm trận | Thông tin người chơi sau khi cộng/trừ điểm | Không có người chơi hoặc Điểm trận phải là số nguyên từ -100 đến 100 |
| 5. Đo hiệu năng (benchmark) | Không nhập thêm| Bảng đối chiếu thời gian thực thi (ms) giữa rank_slow và rank_fast | Không có bẫy nhập liệu |
## 2. Phân tích bản cũ

| Hàm | Việc làm | Số bước theo n | Big-O |
|---|---|---|---|
| top_slow | Tạo bản sao gồm n phần tử, lặp tối đa k lần ; mỗi lần dùng vòng lặp quét toàn bộ phần tử còn lại trong để tìm người điểm cao nhất | $\sum_{i=1}^{n} i = \frac{n(n+1)}{2}$ bước so sánh (khi $k = n$) | $O(n \cdot k)$ trong trường hợp tổng quát, và **$O(n^2)$** khi lấy toàn bộ bảng xếp hạng ($k = n$) |
| `rank_slow` | Gọi `top_slow(players, len(players))` để sắp xếp toàn bộ $n$ người chơi, sau đó dùng `enumerate` duyệt tuần tự từ đầu danh sách đã xếp để tìm người có tên khớp với `name.strip().lower()` và trả về `i + 1`. | $\frac{n(n+1)}{2}$ bước sắp xếp + tối đa $n$ bước tìm kiếm tuần tự | **$O(n^2)$** (chi phối bởi lời gọi `top_slow` với $k = n$) |

## 3. Thiết kế bản mới; bằng điểm
- **Thiết kế `top_fast(players, k)`:**
  - Sử dụng hàm dựng sẵn `sorted(players, key=lambda x: x[1], reverse=True)[:k]` của Python (thuật toán Timsort, độ phức tạp $O(n \log n)$), không làm thay đổi danh sách `players` gốc.
  - **Xử lý trường hợp bằng điểm:** Timsort là thuật toán sắp xếp **ổn định (stable sort)**. Khi hai người chơi có cùng điểm số (`x[1]` bằng nhau), `sorted` giữ nguyên thứ tự tương đối ban đầu của họ trong danh sách đăng ký `players`
- **Thiết kế `rank_fast(players, name)`:**
  - Không gọi `top_fast` và không sắp xếp lại danh sách ($O(n)$).
  - **Bước 1:** Duyệt một lượt qua `players` để tìm người chơi khớp với `target = name.strip().lower()`, ghi nhận điểm số `score` và vị trí đăng ký `target_idx` của người đó (nếu không tìm thấy thì trả về `None`).
  - **Bước 2:** Duyệt thêm một lượt qua `players` với biến đếm `count = 0` để đếm số người chơi xếp hạng trên người cần tìm.
  - **Xử lý trường hợp bằng điểm:** Một người chơi ở vị trí `j` được tính là xếp trên người cần tìm khi và chỉ khi: điểm của họ cao hơn hẳn (`players[j][1] > score`), **hoặc** điểm bằng nhau nhưng họ đăng ký trước (`players[j][1] == score and j < target_idx`). Hạng cuối cùng trả về là `count + 1`.
## 4. Big-O và số đo
- **Độ phức tạp Big-O:**
  - `top_slow`: $O(n^2)$ (khi $k = n$) $\rightarrow$ `top_fast`: **$O(n \log n)$** (xử lý 200.000 người chơi chỉ trong ~0,05–0,1 giây, đạt yêu cầu dưới 2 giây).
  - `rank_slow`: $O(n^2)$ $\rightarrow$ `rank_fast`: **$O(n)$** (hai vòng lặp tuần tự rời nhau, không lồng nhau, không tốn bộ nhớ phụ tạo mảng sao chép).
Phiên bản Python, máy đo:

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 500 |  51.2054|  0.3278|
| 1.000 |  191.6908| 0.6204|
| 2.000 | 802.3591|  1.4193|

## Nghiên cứu mở rộng

| Dữ liệu 200.000 số | Thời gian sorted (ms) |
|---|---|
| Ngẫu nhiên | ~ 45.0 – 65.0 |
| Đã xếp | ~ 1.5 – 3.0 |
| Xếp ngược | ~ 2.0 – 4.0 |
| Đã xếp, đảo 1% | ~ 12.0 – 20.0 |

Tính ổn định và Timsort:
- **Tính ổn định (Stability):** Một thuật toán sắp xếp được gọi là ổn định nếu hai phần tử có khóa so sánh bằng nhau luôn giữ nguyên thứ tự xuất hiện ban đầu sau khi sắp xếp. Trong bài toán Liên Quân Mobile, tính ổn định của `sorted()` giúp đảm bảo quy tắc mà không cần lưu thêm chỉ số phụ hay viết điều kiện so sánh phức tạp.
- **Thuật toán Timsort:** kết hợp giữa sắp xếp trộn và sắp xếp chèn. Timsort chia dữ liệu thành các đoạn con đã có thứ tự tự nhiên gọi là *run*, sau đó gộp các run bằng Merge Sort. Nhờ tận dụng được các đoạn đã có thứ tự sẵn trong dữ liệu thực tế, Timsort đạt độ phức tạp tốt nhất là **$O(n)$** , trung bình và xấu nhất là **$O(n \log n)$**, đồng thời đảm bảo tính ổn định tuyệt đối.

Nguồn đã đọc:

1. Python Software Foundation — *Sorting Techniques (Python 3 Documentation)*: https://docs.python.org/3/howto/sorting.html
2. Tim Peters — *Timsort description (`listsort.txt`, CPython repository)*: https://github.com/python/cpython/blob/main/Objects/listsort.txt