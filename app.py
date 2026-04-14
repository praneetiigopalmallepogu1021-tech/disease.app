from flask import Flask, render_template, request

app = Flask(__name__)

diseases = {
    "diabetes": "A condition where blood sugar levels are too high.",
    "malaria": "A disease caused by parasites transmitted through mosquito bites.",
    "covid": "A viral infection caused by coronavirus affecting lungs.",
    "dengue": "A mosquito-borne viral disease causing fever and body pain."
}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    disease_name = request.form['disease'].lower()
    result = diseases.get(disease_name, "Disease not found in database.")
    return render_template('result.html', disease=disease_name, result=result)

if __name__ == '__main__':
    app.run(debug=True)