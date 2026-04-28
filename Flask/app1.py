
from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)


try:
    with open('restaurant.pkl', 'rb') as f:
        model_data = pickle.load(f)
        df = model_data['df'].reset_index(drop=True)
        # Data cleaning: ensure names are strings and no nulls
        df['name'] = df['name'].fillna('').astype(str)
        cosine_sim = model_data['cosine_sim']
except Exception as e:
    print(f"Error loading model: {e}")

def get_recommendations(title):
    try:
        
        title_lower = title.lower().strip()
        
       
        names_lower = df['name'].str.lower()
        indices = pd.Series(df.index, index=names_lower).drop_duplicates()
        
        if title_lower not in indices:
            return None
            
        idx = indices[title_lower]
        
      
        if isinstance(idx, pd.Series):
            idx = idx.iloc[0]

        sim_scores = list(enumerate(cosine_sim[idx]))
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
        
       
        sim_scores = sim_scores[1:11] 
        
        res_indices = [i[0] for i in sim_scores]
        return df.iloc[res_indices]
    except Exception as e:
        print(f"Error in logic: {e}")
        return None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/extractor')
def extractor():
    return render_template('web.html')

@app.route('/keywords', methods=['POST'])
def keywords():
    res_name = request.form.get('restaurant')
    
    if not res_name:
        return render_template('web.html', error="Please enter a name!")

    results = get_recommendations(res_name)
    
    if results is not None:
        data = results.to_dict(orient='records')
       
        clean_name = res_name.strip().title()
        return render_template('web.html', data=data, name=clean_name)
    
    return render_template('web.html', error=f"'{res_name}' not found!")

if __name__ == '__main__':
    app.run(debug=True)