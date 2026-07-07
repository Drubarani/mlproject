from fastapi import FastAPI
from pydantic import BaseModel
import joblib
app=FastAPI()
model=joblib.load("loan_model.joblib")
class Loanrequest(BaseModel):
    Age:int
    salary:float
@app.get("/")
def home():
  return {"message":"Loan Prediction API is running"}

@app.post("/predict")
def predict(data:Loanrequest):
  input_data=[[data.Age,data.salary]]
  prediction=model.predict(input_data)
  if prediction[0]==1:
    result="Loan Approved"
  else:
    result= "Loan rejection"

  return{"prediction":result}