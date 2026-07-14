from fastapi import APIRouter, FastAPI

from database import init_db
from schemas import EnrollmentCreate, EnrollmentResponse, StudentCoursesResponse

init_db()

app = FastAPI(title="Course Enrollment API")

router = APIRouter()


@router.post("/enrollments", response_model=EnrollmentResponse, status_code=201)
def create_enrollment(payload: EnrollmentCreate):
    pass


@router.get("/students/{student_id}/courses", response_model=StudentCoursesResponse)
def get_student_courses(student_id: int):
    pass


app.include_router(router)
