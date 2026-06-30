# Test 1: Gửi {"student_id": "SV001", "course_id": 1} -> Code cũ vẫn lưu trùng -> Sai
# Test 2: Gửi {"student_id": "SV002", "course_id": 1} -> Code cũ vẫn lưu trùng -> Sai
# Lỗi: Code cũ không check trùng, tạo bản ghi trùng lặp thông tin.
# Sửa lại source code 
from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
app = FastAPI()
enrollments = [
    {
        "id": 1,
        "student_id": "SV001",
        "course_id": 1
    },
    {
        "id": 2,
        "student_id": "SV002",
        "course_id": 1
    }
]
class EnrollmentCreate(BaseModel):
    student_id: str
    course_id: int
@app.post("/enrollments",status_code=201)
def create_enrollment(enrollment: EnrollmentCreate):
    for e in enrollments:
        if e['student_id'] == enrollment.student_id and e['course_id']==enrollment.course_id:
            raise HTTPException(status_code=400, detail="Sinh viên đã đăng ký môn này rồi!")
    new_enrollment = {
        "id": len(enrollments) + 1,
        "student_id": enrollment.student_id,
        "course_id": enrollment.course_id
    }
    enrollments.append(new_enrollment)
    return {
        "message": "Enroll successfully",
        "data": new_enrollment
    }