from fastapi import FastAPI
import os


app=FastAPI()
MY_PROJECT=os.environ.get("MY_API_KEY")

@app.get('/')
def read_index():
    return {'hello3':MY_PROJECT}