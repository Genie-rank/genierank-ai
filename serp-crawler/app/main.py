from fastapi import FastAPI

app = FastAPI(title='Genie Rank Ai - SERP Crawler')

@app.get('/')
def read_root():
    return {'status': 'healthy', 'service': 'serp-crawler'}
