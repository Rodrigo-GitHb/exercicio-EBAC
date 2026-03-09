import asyncio
import httpx
import time
from django.http import HttpResponse

async def http_call_async():
    for num in range(1, 6):
        await asyncio.sleep(1)
        print(num)
    async with httpx.AsyncClient() as client:
        r = await client.get("https://httpbin.org/")
        print(r)

def http_call_sync():
    for num in range(1, 6):
        time.sleep(1)
        print(num)
    r = httpx.get("https://httpbin.org/")
    print(r)

async def async_view(request):
    loop = asyncio.get_event_loop()
    loop.create_task(http_call_async())
    return HttpResponse("Non-blocking HTTP request")

def sync_view(request):
    http_call_sync()
    return HttpResponse("Blocking HTTP request")

# ADICIONE ESTA VIEW AQUI:
async def time_counter_view(request):
    for i in range(1, 11):
        await asyncio.sleep(1)
        print(f"Contador: {i}")
    
    return HttpResponse("Contagem finalizada! Verifique o console.")
