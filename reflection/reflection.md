# MỤC LỤC
* [1. Những khó khăn và cách giải quyết trong quá trình phân tích](#phan1)
* [2. Những kiến thức học được sau khi phân tích](#phan2)
* [3.Nếu có thêm thời gian, nhóm sẽ làm gì?](#phan3)

## 1. Những khó khăn và cách giải quyết trong quá trình phân tích:
<a id="phan1"></a>

Đối với quá trình phân tích của sinh viên 231272084:
- Công việc khó ở quá trình raise idea, khi mỗi người một ý tưởng khác nhau, và cần phải họp và nói chuyện rất nhiều mới thống nhất được hướng đi chung.
- Trong quá trình phân tích, dữ liệu thực tế có rất nhiều rác và nhiều case cần phải dọn (views = 0, phân phối chưa đều ,...)

Đối với quá trình phân tích của sinh viên 23127088:
- Dữ liệu khi lấy từ Youtube API bị lệch phải quá lớn
  → Sử dụng hàm log để biến đổi dữ liệu, giúp giảm độ lệch và làm cho dữ liệu trở nên dễ quản lý hơn.
- Một số video có lượng view cực lớn (outliers) so với phần còn lại của dữ liệu
  → Sử dụng phương pháp loại bỏ outliers dựa trên khoảng tứ phân vị (IQR) để đảm bảo rằng phân tích không bị ảnh hưởng bởi các giá trị ngoại lai này.

Đối với quá trình phân tích của sinh viên 231272250:
- Do việc xử lý và khám phá dữ liệu cần nhiều hơn là những quy tắc, công thức cố định mà phải linh hoạt, cần sự nhạy bén nhất định nên không có một thước đo rõ ràng nào giữa các phương pháp. 
  → Vì vậy thời gian bắt đầu dự án em đã phải research khá nhiều để tích lũy kinh nghiệm và học cách tư duy của người đi trước. Tuy nhiên, trong suốt quá trình thực hiện cũng như khi đồ án hoàn thành, em nhận thấy sản phẩm của nhóm mới chỉ đáp ứng được các yêu cầu đề ra, chứ chưa thể khẳng định là phương án tối ưu nhất.
- Quá trình lựa chọn phương pháp modeling: Do kiến thức hiện tại của em về modeling dừng lại ở những Mô hình, phương pháp chuẩn hóa dữ liệu được giới thiệu ở Nhập môn Khoa học dữ liệu (và Lập trình Khoa học dữ liệu, Nhập môn học máy) nên khi tiếp cận đến những case khác nhau về dữ liệu em chưa có nhiều kinh nghiệm xử lý. 
  → Research nhiều hơn về các mô hình phổ biến tương ứng với từng dạng dữ liệu, tham khảo phương pháp xử lý liên quan.

Đối với quá trình phân tích của sinh viên 23127386:
- Việc lựa chọn biểu đồ nào, cách biểu diễn như nào để biểu diễn dữ liệu sao cho hợp lý. 
  → Tìm hiểu mục đích của bài, các thư viện hỗ trợ để visualize dữ liệu reflection như vậy được k


## 2.Những kiến thức học được sau khi phân tích:
<a id="phan2"></a>

Đối với sinh viên 231272084:
- Học được cách sử dụng Youtube API ver 3.
- Biết dữ liệu thực tế nó sẽ cần phải rất nhiều bước xử lý, và phải hiểu domain dữ liệu.
- Biết được quy trình làm việc nhóm.
- Biết sử dụng github thuần thục hơn.

Đối với sinh viên 23127088:
- Học được cách sử dụng Youtube API để thu thập dữ liệu.
- Hiểu rõ hơn về các phương pháp xử lý dữ liệu, bao gồm việc xử lý dữ liệu bị lệch và loại bỏ outliers.
- Nâng cao kỹ năng phân tích dữ liệu và trực quan hóa dữ liệu bằng các công cụ như Python và các thư viện liên quan.

Đối với sinh viên 231272250:
- Biết được quy trình bài bản của một đồ án Khoa học dữ liệu gồm có những bước nào, chi tiết những bước đó diễn ra như sao, đòi hỏi những gì và thời gian trung bình cần bỏ ra cho từng bước.
- Có thêm kinh nghiệm trong việc thu thập, xử lý và phân tích dữ liệu. Thông qua quá trình thực hiện đồ án, em học được cách nhận diện một số xu hướng dữ liệu tiêu biểu cũng như các dấu hiệu bất thường cần được khảo sát và phân tích sâu hơn.
- Học được nhiều hơn về phương pháp tiền xử lý cho modeling, biết cách đặt câu hỏi từ dữ liệu và dùng dữ liệu để trả lời câu hỏi. 

Đối với sinh viên 231272386:
- Học được quy trình từ thu thập dữ liệu, tiền xử lý, phân tích khám phá (EDA), cho đến xây dựng mô hình
- Hiểu được các phương pháp, các công cụ trong trực quan hóa dữ liệu 
