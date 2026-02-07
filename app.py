from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.prediction_repsonse_validate import predictionresposnse
from schema.user_input import UserInput
from model.predict import predict_output,model,MODEL_VERSION

app=FastAPI()

@app.get('/')
def home():
    return {'message':'Insurance Premium Predicion API is hosted'}

@app.get('/health')
def health_check():
    return{
        'status':'OK',
        'version':MODEL_VERSION,
        'model_loaded':model is not None


    }

#creating predict -endpoint

@app.post('/predict',response_model=predictionresposnse)
def predict_premium(data:UserInput):
    user_input={
        'bmi': data.bmi,
        'age_group':data.age_group,
        'lifestyle_risk':data.lifestyle_risk,
        'city_tier':data.city_tier,
        'income_lpa':data.income_lpa,
        'occupation':data.occupation

    }

    try:
        prediction=predict_output(user_input)
        return JSONResponse(status_code=200,content={'predicted category':prediction})
    
    except Exception as e:
        return JSONResponse(status_code=500,content=str(e))
    

