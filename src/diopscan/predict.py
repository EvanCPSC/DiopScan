from . import app


@app.route("/predict", methods=["POST"])
def predict():
    """
    This function will probably go around the lines of so:

    Source: https://www.datacamp.com/tutorial/machine-learning-models-api-python
    if cnn:
        try:
            json_ = request.json
            query = pd.get_dummies(pd.DataFrame(json_))
            query = query.reindex(columns=model_columns, fill_value=0)

            prediction = list(lr.predict(query))

            return jsonify({'prediction': prediction})

        except:

            return jsonify({'trace': traceback.format_exc()})
    else:
        print ('Train the model first')
        return ('No model here to use')

    """
    return "Not implemented"
