from pydantic import BaseModel

class Complaint(BaseModel):
    title: str
    description: str
    room: str
    student: str


class UserRegister(BaseModel):
    username: str
    password: str


class UserLogin(BaseModel):
    username: str
    password: str