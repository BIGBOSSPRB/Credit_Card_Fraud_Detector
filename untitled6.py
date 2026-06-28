#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import warnings

warnings.filterwarnings("ignore")

get_ipython().run_line_magic('matplotlib', 'inline')


# In[2]:


from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score, roc_curve


# In[3]:


data="card_transdata.csv"  
df=pd.read_csv(data)
print(df.shape)
print(df.head())
print(df['fraud'].value_counts()) 


# In[6]:


X = df.drop("fraud", axis=1)
y = df["fraud"]


# In[7]:


from sklearn.model_selection import train_test_split


# In[8]:


X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2,random_state=10)
X_train.shape, X_test.shape
from sklearn.preprocessing import StandardScaler


# In[9]:


scaler = StandardScaler()
XTT = scaler.fit_transform(X_train)
XTT_test = scaler.transform(X_test)


# In[10]:


scaler = StandardScaler()
XTT = scaler.fit_transform(X_train)
XTT_test = scaler.transform(X_test)


# In[11]:


X_train, X_test


# In[12]:


lr = LogisticRegression(class_weight='balanced', max_iter=1000, random_state=42)
lr.fit(X_train, y_train)  


y_train_lr=lr.predict(X_train)
y_prob_train_lr = lr.predict_proba(X_train)[:,1]  

y_pred_lr = lr.predict(X_test)     
y_prob_lr = lr.predict_proba(X_test)[:,1]  


# In[13]:


print ("Train")
print(classification_report(y_train, y_train_lr))
print(confusion_matrix(y_train, y_train_lr))
print("roc")
roc_auc_lr = roc_auc_score(y_train, y_prob_train_lr)
print("ROC-AUC Score:", roc_auc_lr)

print("test ")
print(classification_report(y_test, y_pred_lr))
print(confusion_matrix(y_test, y_pred_lr))
print("roc")
roc_auc_lr = roc_auc_score(y_test, y_prob_lr)
print("ROC-AUC Score:", roc_auc_lr)


# In[14]:


rf = RandomForestClassifier(n_estimators=100, class_weight='balanced', random_state=20)
rf.fit(X_train, y_train)
y_train_rf = rf.predict(X_train)
y_prob_train_rf = rf.predict_proba(X_train)[:,1]
y_pred_rf = rf.predict(X_test)
y_prob_rf = rf.predict_proba(X_test)[:,1]


# In[15]:


print("Random Forest - Train")
print(classification_report(y_train, y_train_rf))
print(confusion_matrix(y_train, y_train_rf))
print("roc-auc", roc_auc_score(y_train, y_prob_train_rf))

print("Random Forest - Test")
print(classification_report(y_test, y_pred_rf))
print(confusion_matrix(y_test, y_pred_rf))
print("roc-auc:", roc_auc_score(y_test, y_prob_rf))


# In[17]:


import xgboost as xgb


# In[34]:


xgb_model = xgb.XGBClassifier(
    n_estimators=10, 
    scale_pos_weight=6,
    use_label_encoder=False,
    eval_metric='logloss',
    random_state=42
)


# In[35]:


xgb_model.fit(X_train, y_train)
y_train_xgb = xgb_model.predict(X_train)
y_prob_train_xgb = xgb_model.predict_proba(X_train)[:,1]
y_pred_xgb = xgb_model.predict(X_test)
y_prob_xgb = xgb_model.predict_proba(X_test)[:,1]


# In[36]:


print("train")
print(classification_report(y_train, y_train_xgb))
print(confusion_matrix(y_train, y_train_xgb))
print("roc-aurc", roc_auc_score(y_train, y_prob_train_xgb))

print("test")
print(classification_report(y_test, y_pred_xgb))
print(confusion_matrix(y_test, y_pred_xgb))
print("roc-auc", roc_auc_score(y_test, y_prob_xgb))


# In[ ]:


#### we will go with xgboost as it is giving us a very prettier output than the logistic regression ,as well as we are avoiding the rnadom forest as we are getting a very high accuracy 
####(we cant say this a overfiiting because it is high for both train and test, as well as precision ,recall ,f1 valures are quite high too)


# In[38]:


import joblib
joblib.dump(xgb_model, "xgboost_model.pkl")


# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:




