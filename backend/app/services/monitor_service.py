import asyncio
from datetime import datetime
from time import perf_counter
import httpx
from app.db.mongo import db
from app.db.base import SessionLocal
from app.models.target import Target



async def check_target(target):
    try:
        async with httpx.AsyncClient(timeout = 10.0) as client:
            start = perf_counter()
            response = await client.get(target)
            end = perf_counter()
            response_time = (end - start)*1000
            
            return response.status_code, response_time
    
    except httpx.TimeoutException:
        print("HTTP request timed out!")
        return None, None

    except httpx.ConnectError:
        print("Connection failed!")
        return None, None

    except httpx.RequestError as e:
        print(f"HTTP request failed: {e}")
        return None, None


    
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



async def monitor_engine():
    db_session = SessionLocal()

    try:
        targets = db_session.query(Target).all()
        target_data_list = []
        for target in targets:
            print(target.url)
            target_data = {
                "target_id": target.target_id,
                "url": target.url,
                "target_type": target.target_type,
                "interval": target.interval
            }

            target_data_list.append(target_data)

            
    finally:
        db_session.close()


    tasks = []

    for target in target_data_list:
        task = asyncio.create_task(monitor_single_target(target))
        tasks.append(task)
    
    await asyncio.gather(*tasks)       



def mongo_insert(target_id, status_code, response_time):
    collection = db['monitor_logs']     
    collection.insert_one({
        'target_id'      : target_id,
        'status_code'    : status_code,
        'response_time'  : response_time,
        'time_stamp'     : datetime.now()
    })



async def monitor_single_target(target):

    while True:
        if target['target_type'] == "HTTP":
                        status_code, response_time = await check_target(target['url'])
        
        elif target['target_type'] == "TCP":
            host, port = target['url'].split(":")
            status_code, response_time = await check_tcp(host, int(port))

        else:
            print(f"Unknown target type: {target['target_type']}")
            break
        
        mongo_insert(target['target_id'],
                     status_code, 
                     response_time
        )

        await asyncio.sleep(target['interval'])
