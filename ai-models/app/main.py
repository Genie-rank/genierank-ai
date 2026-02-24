from fastapi import FastAPI

app = FastAPI(title='Genie Rank Ai - ML Models')

@app.get('/')
def read_root():
    return {'status': 'healthy', 'service': 'ai-models'}
