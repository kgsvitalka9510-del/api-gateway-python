"""Core gateway."""

from fastapi import FastAPI, Request
from typing import List, Dict
import httpx

class Gateway:
    def __init__(self, routes: List[Dict] = None):
        self.app = FastAPI()
        self.routes = routes or []
        self.client = httpx.AsyncClient()
    
    def add_route(self, path: str, backend: str):
        self.routes.append({"path": path, "backend": backend})
    
    async def proxy(self, request: Request, path: str):
        for route in self.routes:
            if path.startswith(route["path"]):
                url = f"{route['backend']}/{path}"
                response = await self.client.request(
                    request.method, url,
                    headers=dict(request.headers),
                    content=await request.body()
                )
                return response.json()
        return {"error": "Not found"}
    
    def run(self, port: int = 8080):
        import uvicorn
        uvicorn.run(self.app, port=port)
