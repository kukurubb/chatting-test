import uvicorn

def main():
    uvicorn.run(
        app="app.app:app",
        reload=True,
        workers=1,
        port=8081
    )

if __name__ == "__main__":
    main()
