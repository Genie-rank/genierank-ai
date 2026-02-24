from fastapi import FastAPI

app = FastAPI(title='Genie Rank Ai - Core Backend')

@app.get('/')
def read_root():
    return {'status': 'healthy', 'service': 'backend-core'}
