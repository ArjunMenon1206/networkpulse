import asyncio
from datetime import datetime
from time import perf_counter
import httpx
from app.db.mongo import db

async def check_target(target):
    async with httpx.AsyncClient() as client:
        start = perf_counter()
        response = await client.get(target)
        end = perf_counter()
        response_time = (end - start)*1000
        
        return response.status_code, response_time

async def check_tcp(host, port):
    try:
        start = perf_counter()
        reader, writer = await asyncio.open_connection(host,port)
        end = perf_counter()
        response_time = (end-start)*1000
        print("Connection Successful!")
        writer.close()
        await writer.wait_closed()
        return True, response_time
    
    except ConnectionRefusedError:
        print("Connection refused!")
        return False, None
    except TimeoutError:
        print("Connection timed out!")
        return False, None

def mongo_insert(target_id, status_code, response_time):
    collection = db['monitor_logs']     
    collection.insert_one({
        'target_id'      : target_id,
        'status_code'    : status_code,
        'response_time'  : response_time,
        'time_stamp'     : datetime.now()
    })
