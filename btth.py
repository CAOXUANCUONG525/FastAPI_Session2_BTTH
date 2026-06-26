from fastapi import FastAPI, HTTPException, status

app = FastAPI(title="Course Management API")

courses = [
    {
        "id": 1,
        "code": "PY101",
        "name": "Python Basic",
        "level": "beginner",
        "price": 1500000
    },
    {
        "id": 2,
        "code": "FA101",
        "name": "FastAPI Basic",
        "level": "beginner",
        "price": 2000000
    },
    {
        "id": 3,
        "code": "AD201",
        "name": "Advanced Python",
        "level": "intermediate",
        "price": 3500000
    }
]

# API 1: Kiểm tra hệ thống
@app.get("/health")
def health_check():
    return {"message": "API is running"}

# API 2
@app.get("/courses")
def get_all_courses():
    return courses

# API 3
@app.get("/courses/{course_id}")
def get_course_detail(course_id: int):
    # Kiểm tra ràng buộc id hợp lệ
    if course_id <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="ID khóa học phải lớn hơn 0"
        )
    
    # Tìm kiếm khóa học theo id
    for course in courses:
        if course["id"] == course_id:
            return course
            
    # Trả về 404 nếu không tìm thấy
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, 
        detail="Không tìm thấy khóa học"
    )
