#synchronous execution and asynchronous 
#sync --> function waits for an operation to finish
#aync --> can suspend while waiting for an awaitable operation 
'''import time 
def task(name):
    """to illustrate basic execution"""
    time.sleep(2)
    print(name,"completed")
task("order for yash:")
task("order for sandeep:")

#concurrent mechanism
import asyncio
async def task(name):
    await asyncio.sleep(2)
    print(name,"completed")
async def main():
    await asyncio.gather(task("order : A"),
                         task("order : B")) 
asyncio.run(main())'''

# use async def with non-blocking,awaiting libraries.. --> FASTAPI runs ordinary route functions,in a thread pool..
#pydantic --> python data validation and serialization library

from fastapi import FastAPI
import uvicorn
#create an object
app = FastAPI()
@app.get('/')
def home():
    return {"message":"Welcome to FASTAPI"}
if __name__ == "__main__":
    uvicorn.run(app)