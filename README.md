# LAB 6 – An toàn mạng và giám sát hệ thống

- **Họ và tên:** Hà Chí Hân
- **MSSV:** 1150080014
- **Lớp:** 11_ĐH_CNPM1
- **Học phần:** Thực hành Bảo mật thông tin nâng cao

## Nội dung đã thực hiện

1. **Chuẩn bị môi trường & Python cơ bản**
   - `hello.py`, `python_co_ban.py`, `kiem_tra_moi_truong.py`
   - Cài đặt môi trường ảo `.venv` với `scapy`, `requests`, `psutil`, `python-telegram-bot` và kiểm tra Npcap / card Loopback.
2. **Bài 01. Tạo Web Server** (`webserver/`)
   - `webserver_b1.py`: máy chủ web bậc 1 trả văn bản thuần (`200`).
   - `webserver.py`: máy chủ web bậc 2 phân nhánh `/`, `/admin` (`200`) và đường dẫn khác (`404`).
   - `webserver-html.py`, `index.html`, `admin.html`: máy chủ web bậc 3 đọc và trả tệp HTML (`text/html; charset=utf-8`), trả `404` cho đường dẫn không hợp lệ.
3. **Bài 02. Đối chiếu IP và MAC của gateway** (`netscanner/network_scanner.py`)
   - Gửi ARP request tới gateway trên mạng riêng được phép và đối chiếu địa chỉ MAC với `arp -a`.
4. **Bài 03. Bắt gói TCP trên loopback** (`netcapture/network_capture.py`)
   - Bắt lưu lượng TCP trên `127.0.0.1` cổng `8080`, quan sát quá trình bắt tay 3 bước (`S`, `SA`, `A`), trao đổi dữ liệu (`PA`) và đóng kết nối (`FA`/`A`).
5. **Bài 04. Kiểm tra cổng** (`portscanner/port_scanner.py`)
   - Kiểm tra các cổng `80`, `443`, `8080` trên `127.0.0.1` trước và sau khi dừng Web Server (`OPEN` -> `CLOSED (refused)`).
6. **Bài 05. Quan sát ping và chỉnh sửa bản sao ICMP** (`icmp/icmp_listen.py`, `icmp/icmp_change.py`)
   - Bắt các cặp Echo Request (`Type=8`) và Echo Reply (`Type=0`) trên loopback, lưu gói gốc vào `icmp_original.pcap`.
   - Đọc bản sao ngoại tuyến, thay payload thành `LAB6_MODIFIED` (13 byte), tính lại `len` (41 byte) và checksum IPv4/ICMP; không truyền gói đã chỉnh sửa lên mạng.
7. **Bài 06. Giám sát hệ thống và thông báo** (`monitor/`)
   - `monitor_b1.py`, `monitor.py`: thu thập CPU, RAM, ổ đĩa, bộ đếm mạng và tiến trình; ghi 3 mẫu vào `system_monitor.log`.
   - `get_chat_id.py`, `send_test.py`, `monitor-bot.py`, `monitor-bot-offline.py`: hỗ trợ lấy Chat ID, gửi tin thử và gửi/mô phỏng 3 mẫu CPU/RAM định kỳ.
8. **Bài tập mở rộng** (`mo_rong/port_gui.py`, `monitor/monitor-bot-disk.py`)
   - Giao diện Tkinter kiểm tra cổng và bản sao giám sát bổ sung thông tin dung lượng ổ đĩa.

## Lưu ý bảo mật
- Không đưa `.venv/`, `__pycache__/`, `*.pcap`, `*.log`, token bot hay Chat ID lên kho lưu trữ.
