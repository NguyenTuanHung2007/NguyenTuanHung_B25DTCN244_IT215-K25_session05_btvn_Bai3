from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Thi B"},
    {"id": 3, "name": "Le Van C"}
]

courses = [
    {"id": 1, "name": "FastAPI Basic", "capacity": 2},
    {"id": 2, "name": "Python OOP", "capacity": 2}
]

registrations = [
    {"id": 1, "student_id": 1, "course_id": 1},
    {"id": 2, "student_id": 2, "course_id": 1}
]

class RegistrationCreate(BaseModel):
    student_id: int
    course_id: int

@app.post("/registrations", status_code=status.HTTP_201_CREATED)
def create_registration(reg_in: RegistrationCreate):
    # 1. Kiểm tra student_id có tồn tại không
    student = next((s for s in students if s["id"] == reg_in.student_id), None)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    # 2. Kiểm tra course_id có tồn tại không
    course = next((c for c in courses if c["id"] == reg_in.course_id), None)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    # 3.Kiểm tra học viên đã đăng ký khóa học này chưa
    is_duplicate = any(r for r in registrations 
                       if r["student_id"] == reg_in.student_id 
                       and r["course_id"] == reg_in.course_id)
    if is_duplicate:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Student already registered this course"
        )
        
    current_enrolled = len([r for r in registrations if r["course_id"] == reg_in.course_id])
    
    if current_enrolled >= course["capacity"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Course is full"
        )

    new_id = max([r["id"] for r in registrations], default=0) + 1
    new_reg = {
        "id": new_id,
        "student_id": reg_in.student_id,
        "course_id": reg_in.course_id
    }
    
    registrations.append(new_reg)
    
    return new_reg
