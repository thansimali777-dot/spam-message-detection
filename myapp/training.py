import pandas as pd
import torch
from transformers import BertTokenizer, BertModel
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.preprocessing import LabelEncoder
import joblib



data=pd.read_csv("spam_ham_2000.csv")

encoder=LabelEncoder()
data['label']=encoder.fit_transform(data['label'])

x=data['msg']
y=data['label']

x_train,x_test,y_train,y_test=train_test_split(
    x,y,test_size=0.2,random_state=42
)

tokenizer=BertTokenizer.from_pretrained(
    'bert-base-uncased'
)

bert=BertModel.from_pretrained(
    'bert-base-uncased'
)

bert.eval()

def get_embeddings(texts):
    if isinstance(texts, str):
        texts = [texts]

    inputs=tokenizer(
        list(texts),
        padding=True,
        truncation=True,
        return_tensors='pt'

    )

    with torch.no_grad():
        outputs=bert(**inputs)

    embeddings=outputs.last_hidden_state[:,0,:]

    return embeddings.numpy()


x_train_bert=get_embeddings(x_train)
x_test_bert=get_embeddings(x_test)

model=LogisticRegression()

model.fit(x_train_bert,y_train)

print("\n Training Completed")

pred=model.predict(x_test_bert)

print("\n Accuracy:",accuracy_score(y_test,pred))

joblib.dump(model, 'sentiment_model.pkl')
joblib.dump(encoder, 'sentiment_encoder.pkl')


