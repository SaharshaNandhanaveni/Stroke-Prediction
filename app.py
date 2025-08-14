from flask.helpers import url_for
import numpy as np
import pandas as pd
from flask import Flask, request, render_template, redirect
import pickle

app = Flask(__name__)
model = pickle.load(open('model.pickle', 'rb'))

import sklearn
print(f"Scikit-learn version in app.py: {sklearn.__version__}")


@app.route("/")
def home():
    return render_template('index.html')


@app.route('/result', methods=['GET', 'POST'])
def predict():
    if request.method == "POST":
        gender_Male = int(request.form['gender'])
        age = int(request.form['age'])
        hypertension_1 = int(request.form['hypertension'])
        heart_disease_1 = int(request.form['disease'])
        ever_married_Yes = int(request.form['married'])
        work = int(request.form['work'])
        Residence_type_Urban =int( request.form['residence'])
        avg_glucose_level = float(request.form['avg_glucose_level'])
        bmi = float(request.form['bmi'])
        smoking = int(request.form['smoking'])
       # Initialize all work_type flags
        work_type_Never_worked = 0
        work_type_Private = 0
        work_type_Self_employed = 0
        work_type_children = 0

        if work == 1:
            work_type_Never_worked = 1
        elif work == 2:
            work_type_Private = 1
        elif work == 3:
            work_type_Self_employed = 1
        elif work == 4:
            work_type_children = 1
# No need to handle '0' (Government Job) since it's the "default all-zero" category


        smoking_status_formerly_smoked=0 # Corrected line
        smoking_status_never_smoked =0
        smoking_status_smokes=0
        if smoking==1:
            smoking_status_formerly_smoked=1
        elif smoking==2:
            smoking_status_never_smoked =1
        elif smoking==3:
            smoking_status_smokes=1
        input_features = [
        age, avg_glucose_level, bmi, gender_Male,
        hypertension_1, heart_disease_1, ever_married_Yes,
        work_type_Never_worked, work_type_Private,
        work_type_Self_employed, work_type_children,
        smoking_status_formerly_smoked, smoking_status_never_smoked, smoking_status_smokes,
        Residence_type_Urban]


        features_value = [np.array(input_features)]
        
        print("===== DEBUG INFO =====")
        print("Features being sent to model:", input_features)
        print("Feature shape:", np.array(features_value).shape)


        prediction = model.predict(features_value)
        output = prediction[0]
        if output==1:
            return render_template('result.html', prediction_text="The Person has a high chance of Stroke")
        else:
            return render_template('result.html', prediction_text="The Person has a low chance of Stroke")


if __name__ == "__main__":
    app.run(debug=True)

