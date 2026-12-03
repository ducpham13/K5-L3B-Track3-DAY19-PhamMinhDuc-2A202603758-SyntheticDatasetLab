# Team

LAB 19 · Dataset từ environment của bạn. Nhóm 1–3 người · 105 phút trong buổi · nộp 12:45–13:00.

Hai phần: **environment** (task + verifier) và **dataset** (sinh → chấm → lọc). Nộp ba thứ: code, dataset, README một trang. Cách chấm: [RUBRIC.md](RUBRIC.md).

## Thông tin nhóm

- Tên nhóm (`TenNhom`, không dấu, không khoảng trắng): PhamMinhDuc
- Lớp: `L3B`
- Nơi nộp (repo, notebook hoặc thư mục; hình thức tự do, miễn người khác mở ra và hiểu được): GitHub repo này
- Task nhóm chọn: Python code generation — sinh code Python cho bài thuật toán, verifier chạy test cases tự động

## Thành viên

Họ tên đầy đủ và MSSV của mọi thành viên. Nhóm một người chỉ điền dòng 1; nhóm hai người để trống dòng 3.

Vai do nhóm tự chia theo hai phần của lab:

- **Environment:** task, `reset` / action / `step`, chỗ model làm việc.
- **Verifier:** code trả PASS hoặc FAIL kèm lý do, và một ca đã thử lừa verifier (kết quả, và cách vá nếu lách được).
- **Dataset và README:** số lượt sinh, số giữ, vài mẫu bị loại kèm lý do, giới hạn còn thiếu.

| STT | Họ và tên | MSSV | Vai |
| --: | --------- | ---- | --- |
|   1 | Phạm Minh Đức | 2A202603758 | Environment + Verifier + Dataset + README |
|   2 |           |      |     |
|   3 |           |      |     |

## Cá nhân

Mỗi thành viên tự viết một mục bên dưới (chép mẫu, đổi tiêu đề thành họ tên không dấu và MSSV, ví dụ `## NguyenVanAn-20241234`).

## PhamMinhDuc-2A202603758

### Phần việc phụ trách

Cả phần 1 (environment, verifier) và phần 2 (sinh, chấm, lọc). Các file: `src/tasks.py`, `src/verifier.py`, `src/environment.py`, `src/generate.py`, `src/fool_verifier.py`.

### Đóng góp cụ thể

- **Task:** 15 bài thuật toán Python (sum, reverse, fibonacci, two_sum, GCD, binary search, ...) mỗi bài có 3–6 test cases.
- **Verifier:** Trích xuất code từ response → exec → chạy test cases → so sánh output. Kiểm tra: hàm `solve` tồn tại, compile thành công, output đúng với tất cả test cases.
- **Thử lừa verifier:** 6 attack vectors. Kết quả: hardcoded answers lừa được (fix: random tests), import os lừa được (fix: sandbox), modify globals lừa được (fix: subprocess), wrong type bị bắt, infinite loop treo (fix: timeout).
- **Dataset:** 75 lượt sinh, 54 giữ (PASS), 21 loại (FAIL). Pass rate 72%. Loại vì: sai logic (two_sum luôn return [0,1]), thiếu xử lý edge case (flatten chỉ 1 cấp), thiếu case-insensitive (count_vowels).
- **Dùng AI coding assistant:** Claude Code hỗ trợ viết code và README.

### Bằng chứng

- Files: `src/tasks.py`, `src/verifier.py`, `src/environment.py`, `src/generate.py`, `src/fool_verifier.py`
- Dataset: `dataset/accepted.jsonl` (54 records), `dataset/rejected.jsonl` (21 records), `dataset/summary.json`
- Tái lập: `cd src && python generate.py --rounds 5 --seed 42` → 75 runs, 54 accepted, 21 rejected
