import time
import os

settings={
'token': os.getenv("DISCORD_TOKEN") or '',
'uptime': int(time.time())}
