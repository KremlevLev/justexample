from sqlalchemy import Column, Integer, String, Float, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker, Session
from fastapi import FastAPI, Depends
import uvicorn

DATABASE_URL = "postgresql+psycopg://postgres:mysecretpassword@db:5432/postgres"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
app = FastAPI()
Base = declarative_base()

class PredictionLog(Base):
    __tablename__ = 'predictions'
    id = Column(Integer,primary_key=True)
    input_text = Column(String)
    score = Column(Float)

Base.metadata.create_all(engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get('/predict')
def predict(text:str,db:Session=Depends(get_db)):
    fake_score=0.88
    new_log = PredictionLog(input_text=text,score=fake_score)
    db.add(new_log)
    db.commit()
    return {'status':'ok','text':text,'score':fake_score}

@app.get("/logs")
def get_logs(db: Session = Depends(get_db)):
    logs = db.query(PredictionLog).all()
    return logs

#uvicorn.run(app, host='0.0.0.0', port=5001)

#Base.metadata.create_all(engine)
#
#new_log = PredictionLog(input_text='privet',score=0.99)
#session.add(new_log)
#session.commit()

#def create_idk(text,num):
#    new_log = PredictionLog(input_text=text,score=num)
#    session.add(new_log)
#    session.commit()

#for _ in range(10):
#    create_idk('hello',0.1245)
#
#log = session.query(PredictionLog).get(2)
#print(log.input_text)
#
#bad_preds = session.query(PredictionLog).filter(PredictionLog.score < 0.5)
#for item in bad_preds:
#    print(f'слабое {item.input_text} scor {item.score}')