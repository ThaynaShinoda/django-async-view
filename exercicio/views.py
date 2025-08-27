import asyncio
import httpx
from django.http import HttpResponse

async def contador_tempo():
  for num in range(1, 11):
    await asyncio.sleep(1)
    print (num)

  async with httpx.AsyncClient() as client:
    r = await client .get("https://httpbin.org")
    print(r)

async def async_view(request):
  loop = asyncio.get_event_loop()
  loop.create_task(contador_tempo())
  return HttpResponse("A view foi chamada! O contador está rodando em background (veja no terminal).")