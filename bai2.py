# endpoint trong source code là /student 
# vì endpoint trong code là student chứ không phải students
# vì nó sai tên ( nên là danh từ số nhiều )
# dòng return students[0] chưa rõ lấy id của học sinh nào để trả về
# nên có đường dẫn là /students/{id}
from fastapi import FastAPI

app = FastAPI()
students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

@app.get("/students/{id}")
def get_student(id: int):
    return students[id - 1]
