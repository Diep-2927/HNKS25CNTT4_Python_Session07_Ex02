transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

transaction = transaction.strip()

parts = transaction.split("|")

# Bước 3: Chuẩn hóa dữ liệu
student_name = parts[0].title()
course_code = parts[1]
amount = int(parts[2])           
status = parts[3].upper()

# Bước 4: In ra theo đúng yêu cầu
print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", f"{amount:,} VND")
print("Trạng thái:", status)