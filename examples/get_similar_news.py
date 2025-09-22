from the_news_api.client import NewsAPIClient
import asyncio
import dotenv
import os
from pathlib import Path


async def main(api_token: str):
    uuid = "c3560c1f-f8a7-4e26-9e00-7934b1f5aa0e"
    output_path = Path(f"similar_news_{uuid}.json")

    if output_path.exists():
        print(f"File {output_path} already exists. Skipping fetch.")
        return

    async with NewsAPIClient(api_token) as client:
        response = await client.get_similar_news(
            uuid=uuid,
        )

        with output_path.open("w") as f:
            f.write(response.model_dump_json(by_alias=True, indent=2))


if __name__ == "__main__":
    dotenv.load_dotenv()

    API_TOKEN = os.getenv("API_TOKEN")

    if not API_TOKEN:
        raise ValueError("API_TOKEN environment variable not set.")

    asyncio.run(main(API_TOKEN))
