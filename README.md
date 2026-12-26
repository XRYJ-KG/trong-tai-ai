# Trọng tài AI

AI hay báo "xong rồi" khi chưa xong, dẫn tệp không tồn tại, hoặc đưa con số không có trong nguồn. Công cụ này kiểm bài giao trước khi bạn tin.

Một tệp Python, không cần cài thư viện.

## Chạy thử

```bash
python trong_tai.py vi-du/bao-cao.md --goc vi-du --nguon vi-du/so-lieu.csv
```

```text
DUNG  tep        doanh_thu.py:2  (có)
SAI   tep        kiem_thu.py  (không có tệp này)
DUNG  so         1.200  (có trong nguồn)
NGHI  so         45  (không thấy trong nguồn)

1 sai, 1 đáng nghi, 2 đúng
```

Báo cáo mẫu nhắc `kiem_thu.py` (không có) và con số 45% (nguồn không có). Công cụ bắt cả hai, mã thoát 1.

## Kiểm những gì

| Lớp | Việc | Bật bằng |
|---|---|---|
| Máy | Tệp và số dòng được nhắc có thật không | luôn bật |
| Máy | Con số trong báo cáo có trong nguồn không | `--nguon tep` |
| Máy | Link còn sống không | `--mang` |
| AI thứ hai | Đọc báo cáo, diff, nguồn và tìm chỗ sai | `--trong-tai "claude -p"` |

`--trong-tai` nhận bất kỳ lệnh nào đọc đề từ stdin và in ra JSON, ví dụ `claude -p`, `codex exec -`, `ollama run qwen3:4b`. Nên dùng model khác với model đã làm bài.

Gắn vào CI: mã thoát 1 khi có mục `SAI`.

## Chưa có, nói thẳng

- Số "không thấy trong nguồn" chỉ là **đáng nghi**: số tính ra từ số khác (phần trăm, tổng) cũng bị đánh dấu.
- Số một chữ số được bỏ qua.
- Link sống không có nghĩa là trang đó nói đúng điều được dẫn.
- AI trọng tài cũng có thể sai, và nội dung bị kiểm có thể cố dụ nó. Đừng cho lệnh trọng tài quyền sửa tệp hay chạy lệnh.
- Chưa tự chạy bài thử của dự án bạn.
- Khi bật `--trong-tai` với model trên mạng, báo cáo, diff và nguồn được gửi cho nhà cung cấp đó.

## Gần giống

[Verik](https://github.com/veriks/verik) và [TruthGuard](https://github.com/spyrae/truthguard) đối chiếu việc agent code nói đã làm. Repo này nhỏ hơn, tiếng Việt, gộp kiểm tệp, số liệu và link cho cả báo cáo lẫn code.

## Giấy phép

MIT
