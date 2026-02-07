
import pickle
import pandas as pd


#importing that ai model
with open('model/model.pkl','rb') as f:
    model=pickle.load(f)


MODEL_VERSION = "1.0.0"

#class lables from model.(doing to match probabilities to class name)
class_labels = model.classes_.tolist()



def predict_output(user_input:dict):
    df=pd.DataFrame([user_input])
    #predicted the class
    predicted_class=model.predict(df)[0]

    #get the probabilities(we can get since we have used random forest and that gives probability as well)

    probabilities=model.predict_proba(df)[0]
    confidence=max(probabilities)

    #mapping
    class_probs=dict(zip(class_labels,map(lambda p: round(p,4),probabilities)))

    return{
        "predicted category":predicted_class,
        "confidence":round(confidence,4),
        "class_probabilities":class_probs
    }


    