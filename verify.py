import asyncio
from backend.services.virustotal import VirusTotalService

async def main():
    vt = VirusTotalService()
    url = "http://example.com"
    print(f"Checking {url}")
    result = await vt.check_url(url)
    print("Result:", result)

if __name__ == "__main__":
    asyncio.run(main())
