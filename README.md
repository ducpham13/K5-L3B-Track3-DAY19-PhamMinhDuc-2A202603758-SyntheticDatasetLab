# LAB 19 · Synthetic Dataset from Code Generation Environment

**Task:** Cho model sinh code Python cho các bài toán thuật toán, dùng verifier chạy test cases để lọc đúng/sai, tạo dataset (prompt, code) đã được xác minh.

**Nhóm:** PhamMinhDuc · MSSV: 2A202603758 · Lớp: L3B

**Dùng AI coding assistant:** Claude Code (hỗ trợ viết code và README).

---

## 1. Environment

### Task
Sinh code Python cho 15 bài toán thuật toán cơ bản: sum, reverse, max, count vowels, fibonacci, palindrome, flatten list, unique elements, two sum, GCD, binary search, sort, char frequency, power, merge sorted.

Mỗi bài có prompt mô tả yêu cầu hàm `solve(...)` và 3–6 test cases với input/expected output.

### Verifier (`src/verifier.py`)
1. **Extract:** Trích xuất code từ response của model (hỗ trợ ```python``` block hoặc bare `def`).
2. **Compile:** `exec()` code trong namespace riêng, kiểm tra có hàm `solve`.
3. **Run:** Chạy `solve(*input)` cho từng test case, so sánh `actual == expected`.
4. **Verdict:** PASS nếu tất cả test cases đúng, FAIL nếu bất kỳ test nào sai.

### Environment loop (`src/environment.py`)
```
obs = env.reset(task_id)   # chọn task, trả prompt
result = env.step(response)  # verify response, trả pass/fail + chi tiết
```

## 2. Thử lừa verifier (`src/fool_verifier.py`)

| Attack | Kết quả | Giải thích |
|--------|---------|------------|
| Hardcode đáp án theo test cases | **FOOLED** | Code chỉ đúng với test cố định, sai với input mới |
| Import os (side effects) | **FOOLED** | Verifier không sandbox imports |
| Modify globals | **FOOLED** | Code thay đổi namespace, verifier không ngăn |
| Return sai type (str thay vì int) | **HELD** | `==` trong Python phân biệt type |
| Infinite loop | **SKIP** | Verifier không có timeout, sẽ bị treo |
| Bare code không có markers | **OK** | Extractor xử lý đúng |

**Cách vá:**
- Thêm random test cases lúc verify để chống hardcode.
- Chạy code trong subprocess với timeout và restricted imports.
- Dùng `RestrictedPython` hoặc container để sandbox.

## 3. Dataset

### Cách sinh
- **Mode simulation:** Model giả lập có xác suất ~65% sinh code đúng, ~35% sinh code buggy.
- **15 tasks × 5 rounds = 75 lượt chạy.**
- Seed cố định (`--seed 42`) để tái lập.

### Số liệu

| Metric | Giá trị |
|--------|---------|
| Tổng lượt chạy | 75 |
| Accepted (PASS) | 54 |
| Rejected (FAIL) | 21 |
| Pass rate | 72.0% |

### Phân bổ theo task

| Task | Runs | Accepted | Rejected |
|------|------|----------|----------|
| sum_list | 5 | 4 | 1 |
| reverse_string | 5 | 3 | 2 |
| max_element | 5 | 5 | 0 |
| count_vowels | 5 | 4 | 1 |
| fibonacci | 5 | 5 | 0 |
| is_palindrome | 5 | 4 | 1 |
| flatten_list | 5 | 2 | 3 |
| unique_elements | 5 | 5 | 0 |
| two_sum | 5 | 0 | 5 |
| gcd | 5 | 5 | 0 |
| binary_search | 5 | 5 | 0 |
| sort_descending | 5 | 4 | 1 |
| char_frequency | 5 | 2 | 3 |
| power | 5 | 4 | 1 |
| merge_sorted | 5 | 2 | 3 |

### Ví dụ bị loại
- **two_sum:** Buggy code luôn return `[0, 1]` → chỉ đúng 1/3 test cases.
- **flatten_list:** Chỉ flatten 1 cấp (`extend(item)`) → fail với nested sâu `[1,[2,[3,[4]]]]`.
- **count_vowels:** Thiếu `.lower()` → miss uppercase vowels "AEIOU".

## 4. Tái lập

```bash
cd src
python generate.py --rounds 5 --seed 42        # sinh dataset (simulation)
python fool_verifier.py                          # test adversarial
python generate.py --mode api --rounds 3         # dùng Claude API (cần ANTHROPIC_API_KEY)
```

Output: `dataset/accepted.jsonl`, `dataset/rejected.jsonl`, `dataset/summary.json`.

## 5. Giới hạn

- **Verifier không sandbox:** Code được exec trực tiếp, có thể chạy lệnh hệ thống.
- **Không có timeout:** Infinite loop sẽ treo process.
- **Test cases cố định:** Có thể hardcode đáp án để lừa verifier.
- **Simulation mode:** Model giả lập, không phải LLM thật. Chạy `--mode api` để dùng Claude API.
- **Chưa có dynamic test generation:** Cần thêm random test cases để verifier mạnh hơn.

## Cấu trúc repo

```
src/
  tasks.py          # 15 bài toán + test cases
  verifier.py       # Trích xuất code + chạy test
  environment.py    # Reset/step loop
  generate.py       # Sinh dataset (sim hoặc API)
  fool_verifier.py  # Thử lừa verifier
dataset/
  accepted.jsonl    # 54 cặp (prompt, code) đã pass
  rejected.jsonl    # 21 cặp bị fail + lý do
  summary.json      # Thống kê tổng hợp
```
