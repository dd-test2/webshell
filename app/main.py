from fastapi import FastAPI
import uvicorn

app = FastAPI(title="FastAPI Boilerplate")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


def main() -> None:
    uvicorn.run("app.main:app", host="0.0.0.0", port=80)


if __name__ == "__main__":
    main()
