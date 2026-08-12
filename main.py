import uvicorn  # import the ASGI server

if __name__ == "__main__":
    uvicorn.run(
        "src.e_commerce.app:app", # path to your FastAPI instance: "module.path:variable_name"
        host="0.0.0.0",  # listen on all network interfaces
        port=8000,
        reload=False) # auto-restart server on code changes (dev only, remove in prod)