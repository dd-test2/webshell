import httpx
from fastapi import FastAPI
import uvicorn

app = FastAPI(title="FastAPI Boilerplate")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/request")
async def request_host(host: str) -> dict[str, object]:
    url = host if host.startswith(("http://", "https://")) else f"http://{host}"

    try:
        async with httpx.AsyncClient(
            timeout=10.0,
            follow_redirects=True,
            verify=False,
        ) as client:
            response = await client.get(url)
    except httpx.HTTPError as exc:
        return {"url": url, "error": str(exc)}

    return {
        "url": str(response.url),
        "status_code": response.status_code,
        "body": response.text,
    }


def main() -> None:
    uvicorn.run("app.main:app", host="0.0.0.0", port=80)


if __name__ == "__main__":
    main()
