import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from database import get_all_jobs

def train_model():
    jobs = get_all_jobs()
    
    if len(jobs) < 5:
        return None, None, "Not enough data to train. Add more applications first"
    
    df = pd.DataFrame(jobs, columns=["ID", "Company", "Position", "Status", "Date Applied", "Notes"])
    
    df["Outcome"] = df["Status"].apply(lambda x:1 if x in["Interview", "Offer"] else 0)
    
    #LabelEncoder Encoder text columns to numbers
    le_company = LabelEncoder()
    le_position = LabelEncoder()
    
    df["Company_encoder"] = le_company.fit_transform(df["Company"].str.lower().str.strip())
    df["Position_encoder"] = le_position.fit_transform(df["Position"].str.lower().str.strip())
    
    #Features and target
    X = df[["Company_encoder", "Position_encoder"]]
    Y = df["Outcome"]
    
    #Train model
    X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, random_state=42)
    
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, Y_train)
    
    return model, (le_company, le_position), None
     
def predict_callback(company, position):
    model, encoders, error = train_model()
    
    if error:
        return None, error
    
    le_company, le_position = encoders
    
    #Handle unseen company, position
    company_clean = company.lower().strip()
    position_clean = position.lower().strip()
    
    known_company = list(le_company.classes_)
    known_position = list(le_position.classes_)
    
    if company_clean not in known_company:
        company_clean = known_company[0]
        
    if position_clean not in known_position:
        position_clean = known_position[0]
    
    #Encoder input company position    
    company_encoded = le_company.transform([company_clean])[0]
    position_encoded = le_position.transform([position_clean])[0]
    
    # Predict
    feature = pd.DataFrame([[company_encoded,position_encoded]],
                            columns=["Company_encoder","Position_encoder"])
    
    Probability = model.predict_proba(feature)[0][1]
    
    return round (Probability * 100, 1), None