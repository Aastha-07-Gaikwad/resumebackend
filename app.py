from fastapi import FastAPI,Depends,Form, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import models
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from passlib.context import CryptContext
from resume_parser import extract_text
from skill_extractor import extract_skills
from matcher import match_resume_to_jobs
app=FastAPI()
app.add_middleware(
    CORSMiddleware,
   #allow_origins=["http://localhost:5173"],
    allow_origins=["https://grand-chebakia-6a7d66.netlify.app"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
models.Base.metadata.create_all(bind=engine) #here all db tables are created from classes
pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

def hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(
        plain_password,
        hashed_password
    )

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def create_admin():
   try: 
    db = SessionLocal()
    hashed_password = hash_password("admin123")
    new_user = models.User(username="admin", password=hashed_password,role="ADMIN")
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
   except:
       print("Admin already present")

create_admin()
class RegisterDto(BaseModel):
    username:str
    password:str
    role:str

class LoginDto(BaseModel):
    username:str
    password:str

class JobDto(BaseModel):
    title:str
    description:str
    skills:str


@app.post("/register")
def register(r:RegisterDto,db:Session=Depends(get_db)):
    hp=hash_password(r.password)
    new_user = models.User(username=r.username, password=hp,role=r.role)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message":"Registration Successful","user":new_user}

@app.get("/users")
def getusers(db:Session=Depends(get_db)):
    users=db.query(models.User).all()
    return {"data":users}

@app.post("/login")
def login(log:LoginDto,db:Session=Depends(get_db)):
     db_user = db.query(models.User).filter(
        models.User.username == log.username
      ).first()
     if not db_user:
        return {"message": "User not found"}

     if not verify_password(log.password, db_user.password):
        return {"message": "Invalid password"}

     return {"message": "Login success","user":db_user}


@app.get("/resumes/{uname}")
def get_resumes(uname:str,db: Session = Depends(get_db)):
    resumes = db.query(models.Resume).filter(models.Resume.username==uname).all()
    return resumes


@app.get("/match/{resume_id}")
def match(resume_id: int, db: Session = Depends(get_db)):
    resume = db.query(models.Resume).get(resume_id)
    print(resume)
    jobs = db.query(models.Job).all()
    print(jobs)
    results = match_resume_to_jobs(resume.skills, jobs)
    return results

@app.post("/upload-resume/")
async def upload_resume(
    username: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    content = extract_text(file.file)

    skills = extract_skills(content)
    print("Extracted skills=",skills)
    resume = models.Resume(
        name=file.filename,
        content=content,
        username=username,
        skills=skills
    )

    db.add(resume)
    db.commit()

    return {
        "message": "Resume uploaded"
       
    }


@app.post("/jobs")
def add_job(r:JobDto,db:Session=Depends(get_db)):
    job = models.Job(title=r.title, description=r.description,skills=r.skills)
    db.add(job)
    db.commit()
    db.refresh(job)

    return {"message":"Job Added Successfully"}

@app.get("/jobs")
def get_jobs(db:Session=Depends(get_db)):
    jobs=db.query(models.Job).all()
    return {"data":jobs}