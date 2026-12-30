import certifi,os,json,asyncio
certifi.where=lambda:'/root/.ccr/ca-bundle.crt'
import edge_tts
N=json.load(open('narr.json'));sem=asyncio.Semaphore(3)
async def one(k,t):
  async with sem:
    for a in range(3):
      try: await edge_tts.Communicate(t,"en-GB-SoniaNeural",rate="-5%",proxy=os.environ['HTTPS_PROXY']).save(k+'.mp3');return
      except Exception as e: err=e;await asyncio.sleep(2)
    raise err
async def m(): await asyncio.gather(*(one(k,t) for k,t in N.items() if not os.path.exists(k+'.mp3')))
asyncio.run(m())
