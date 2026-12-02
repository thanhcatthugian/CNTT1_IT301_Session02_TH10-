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