# learnflowx-interaction-service
Interaction Service (M5) - Q&amp;A, Support Tickets, WebSocket realtime
## Giới thiệu
Interaction Service là backend service trong hệ thống **LearnFlowX (E-learning Platform)**, chịu trách nhiệm xử lý các tương tác realtime giữa người học và hệ thống.
Service này được xây dựng bằng **FastAPI**, sử dụng **MongoDB** và hỗ trợ **WebSocket realtime**.
## Chức năng chính
### 1. Q&A System (Hỏi đáp trong bài học)
- Sinh viên đặt câu hỏi trong quá trình học
- Trợ giảng (TA) trả lời câu hỏi
- Theo dõi trạng thái đã được giải đáp hay chưa
### 2. Support Tickets
- Sinh viên gửi yêu cầu hỗ trợ (kỹ thuật, nội dung, hệ thống)
- TA cập nhật trạng thái và phản hồi ticket
### 3. Notifications
- Gửi thông báo khi có câu trả lời mới
- Thông báo trạng thái xử lý ticket
### 4. WebSocket Realtime
- Hỗ trợ giao tiếp realtime (chat, notification)
- Phục vụ cho frontend cập nhật dữ liệu tức thời
## Công nghệ sử dụng
- **Backend Framework:** FastAPI (Python)
- **Database:** MongoDB (Motor - Async)
- **Realtime:** WebSocket
- **API Documentation:** Swagger (OpenAPI)
## Cách chạy project
1. Cài đặt thư viện
pip install -r requirements.txt
2. Chạy MongoDB
mongodb://localhost:27017
3. Chạy server
uvicorn app.main:app --reload
4. Swagger UI
Truy cập: http://127.0.0.1:8000/docs




