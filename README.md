# omnivia-lab

Census và kiểm chứng nội bộ số liệu abstract **OMNIVIA Technical
Report** (arXiv:2612.45296, nộp 28/12/2026; Maxim Smolyakov và 19 tác
giả). Lab này **không tái lập hệ gốc**; nó hình thức hoá những gì
abstract công bố bằng số học chính xác (`fractions.Fraction`, thư viện
chuẩn thuần), tách rõ chặn suy ra được, mô hình đồ chơi, và điều
abstract không nêu.

## Số liệu abstract dùng ở đây

- OMNIVIA: hệ omni-modal tiếng Nga mã nguồn mở cho hội thoại
  full-duplex thời gian thực, kiến trúc tandem: **Thinker** (mô hình
  ngôn ngữ ngoài, chuẩn bị câu trả lời/phân tích video/gọi công cụ)
  + **Talker** (mô hình tiếng nói full-duplex **3B tham số**, nghe và
  nói đồng thời, backchannel ngắn, phản ứng ngắt lời với bước điều
  khiển **80 ms**). Hỗ trợ voice cloning từ mẫu âm thanh.
- Huấn luyện Talker bằng **2 pipeline** chuẩn bị dữ liệu: gán nhãn hội
  thoại tự nhiên + sinh hội thoại full-duplex tổng hợp có backchannel
  và ngắt lời mô hình hoá.
- Lượng tử hoá INT8 + tối ưu suy luận streaming: Talker chạy thời gian
  thực trên **một RTX 3080 tiêu dùng, 10 GB VRAM**.
- Bản thích ứng tiếng Nga của Full-Duplex-Bench-v2: điểm trung bình
  **4,48/5 mỗi lượt**.
- Abstract không nêu: kích thước/độ trễ Thinker, số lượt (turn) của
  benchmark, phân phối điểm theo lượt, điểm baseline so sánh, độ trễ
  phản hồi đầu-cuối, hay chất lượng voice cloning định lượng.

## Phát hiện chính

- **4,48/5 = 112/125 = 89,6% thang điểm**, thiếu hụt 13/25 = 0,52
  điểm (10,4% thang); khoảng làm tròn [4,475; 4,485) tương ứng
  [89,5; 89,7)% thang.
- **Trung bình không xác định phân phối**: đều 4,48 mọi lượt, trộn
  48% điểm 5 + 52% điểm 4, trộn 74% điểm 5 + 26% điểm 3, hay 89,6%
  điểm 5 + 10,4% điểm 0 đều cho đúng 4,48. Điều trung bình *có* chặn
  được: nếu điểm nguyên thì ít nhất **48% lượt đạt 5**; tỉ lệ lượt
  ≤ 3 tối đa **26%** (Markov trên thiếu hụt), lượt ≤ 4 tối đa 52%.
- **Bước 80 ms = 12,5 bước/giây** (750/phút, 45.000/giờ). Đồ chơi
  lượng tử hoá: ngắt lời đến ngẫu nhiên theo pha lưới điều khiển chờ
  trung bình 40 ms, xấu nhất 80 ms trước khi bước kế phản ứng được —
  thời gian tính toán cộng thêm không được nêu, nên 80 ms là nhịp
  điều khiển, không phải độ trễ phản ứng đầu-cuối.
- **Trọng số Talker chỉ chiếm thiểu số ngân sách VRAM**: 3B tham số
  INT8 ≈ 3 GB = **30% của 10 GB**, dư 7 GB cho KV cache/activation/
  audio; BF16 sẽ là 6 GB = 60%, dư 4 GB — INT8 tiết kiệm đúng 3 GB,
  tức 30 điểm phần trăm ngân sách. Nhưng "3B" một chữ số có nghĩa
  tương thích [2,5B; 3,5B), trọng số INT8 có thể 2,5–3,5 GB.
- **Đồ chơi tính toán**: forward dense ~2 FLOP/tham số/bước cho
  2 × 3B × 12,5 = **75 GFLOP/s** riêng Talker — nhỏ so với GPU tiêu
  dùng, nút thắt thực tế nằm ở streaming/audio và Thinker, mà kích
  thước Thinker abstract không nêu nên tổng tham số hệ không xác
  định được từ abstract.
- **Độ chính xác của 4,48 không xác định**: không số lượt, không độ
  lệch. Đồ chơi: chứng nhận thật > 4,40 với sd mỗi lượt = 1 cần
  ≥ 601 lượt; sd = 0,5 cần ≥ 151 lượt.
- **Tandem che độ trễ Thinker bằng backchannel**: Thinker nghĩ 1 giây
  = 12,5 bước điều khiển Talker phải lấp; abstract không cho độ trễ
  Thinker nên không kiểm chứng được mức che phủ thực tế.

## Chạy

```bash
python3 -m pytest tests/ -q        # hoặc: python3 -c chạy từng test
python3 benchmarks/run_benchmarks.py
```

## English summary

Exact-arithmetic census of the OMNIVIA abstract (arXiv:2612.45296):
a 3B-parameter full-duplex Talker with an 80 ms control step running
INT8 in real time on a 10 GB RTX 3080, scoring 4.48/5 per turn on a
Russian Full-Duplex-Bench-v2 adaptation. The lab shows 4.48/5 =
112/125 of scale with a 0.52-point deficit; the mean alone is
compatible with uniform 4.48, a 48/52 mix of 5s and 4s, or 89.6% 5s
with 10.4% 0s, while still bounding integer-score perfect turns at
>=48% and <=3 turns at <=26%. The 80 ms step is 12.5 steps/s with a
toy 40 ms mean quantization wait before compute; INT8 weights are
~3 GB = 30% of the 10 GB budget (BF16 would be 60%); a toy dense
forward is 75 GFLOP/s for Talker alone. Thinker size/latency, turn
count, score spread, and baselines are not stated, so total system
size and the precision of 4.48 are unidentified from the abstract.
Standard library only; does not reproduce the original system.

## Nguồn

- arXiv:2612.45296 — OMNIVIA Technical Report (abstract, nộp
  28/12/2026): https://arxiv.org/abs/2612.45296
