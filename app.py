from fastapi import FastAPI
app=FastAPI(title='apple')
@app.get('/api/health')
def h(): return {'status':'ok','node':'apple'}
