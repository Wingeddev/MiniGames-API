from minigames import app


if __name__ == "__main__":
	import uvicorn

	uvicorn.run("minigames:app", host="0.0.0.0", port=8000, reload=True)

