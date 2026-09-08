from tavily import TavilyClient
import time
from dotenv import load_dotenv

load_dotenv()

start = time.time()
tc = TavilyClient()

res = tc.search("Chicken soup recipe")

print(res)
print(f"Tavily time: {time.time() - start:.2f}s")