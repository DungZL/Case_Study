# 🧠 Bài toán tối ưu hóa quảng cáo trực tuyến Knapsack - Quy hoạch động

## 📌 Ý tưởng thuật toán

Thuật toán sử dụng phương pháp **quy hoạch động (Dynamic Programming)** để giải bài toán dựa trên bài toán cơ sở
Knapsack 0/1

Ta xây dựng bảng hai chiều `dp`, trong đó:
- `dp[i][w]` là lợi nhuận lớn nhất khi xét `i` quảng cáo đầu tiên với ngân sách `w`.

Tại mỗi bước, có 2 lựa chọn:
- Không chọn quảng cáo → giữ nguyên giá trị
- Chọn quảng cáo (nếu đủ ngân sách) → cộng thêm lợi nhuận

Sau khi tính xong bảng `dp`, giá trị `dp[n][W]` là kết quả tối ưu.

Để tìm các quảng cáo được chọn, ta thực hiện **truy vết ngược** từ bảng `dp`.

---

## ⏱️ Độ phức tạp

- Thời gian: `O(n × W)`
- Bộ nhớ: `O(n × W)`

Trong đó:
- `n`: số quảng cáo
- `W`: ngân sách

---

## ⚖️ Ưu điểm và nhược điểm

### ✅ Ưu điểm

- Tìm được lời giải tối ưu
- Dễ hiểu, dễ cài đặt
- Áp dụng được nhiều bài toán thực tế

### ❌ Nhược điểm

- Tốn bộ nhớ khi `W` lớn
- Thời gian chạy tăng theo ngân sách
- Cần truy vết để tìm nghiệm cụ thể

