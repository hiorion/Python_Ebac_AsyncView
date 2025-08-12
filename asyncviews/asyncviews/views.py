import asyncio
import httpx
from time import sleep
from django.http import HttpResponse

# Função assíncrona
async def http_call_async():
    for num in range(1, 6):
        await asyncio.sleep(1)
        print(num)

    async with httpx.AsyncClient() as client:
        r = await client.get("https://httpbin.org")
        print(f"Status: {r.status_code}")
        print(f"Conteúdo: {r.text[:100]}...")  # Mostra apenas os primeiros 100 caracteres

# Função síncrona
def http_call_sync():
    for num in range(1, 6):
        sleep(1)
        print(num)

    r = httpx.get("https://httpbin.org")
    print(f"Status: {r.status_code}")
    print(f"Conteúdo: {r.text[:100]}...")

# View assíncrona (não bloqueante)
async def async_view(request):
    asyncio.create_task(http_call_async())  # Executa em paralelo
    return HttpResponse("Non-blocking HTTP request")

# View síncrona (bloqueante)
def sync_view(request):
    http_call_sync()
    return HttpResponse("Blocking HTTP request")
