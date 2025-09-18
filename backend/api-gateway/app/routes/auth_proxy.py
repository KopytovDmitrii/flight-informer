from fastapi import APIRouter, Request, Response
import httpx
import os

router = APIRouter()

AUTH_SERVICE_URL = os.environ["AUTH_SERVICE_URL"]

@router.api_route("/{path:path}", methods=["GET", "POST"])
async def proxy(request: Request, path: str):
    async with httpx.AsyncClient() as client:
        url = f"{AUTH_SERVICE_URL}/auth/{path}"
        
        headers = {k: v for k, v in request.headers.items() if k.lower() != 'host'}

        rp = await client.request(
            method=request.method,
            url=url,
            headers=headers,
            params=request.query_params,
            content=await request.body(),
            cookies=request.cookies,
            follow_redirects=False
        )

        response = Response(
            content=rp.content,
            status_code=rp.status_code,
            headers=dict(rp.headers)
        )
        
        if 'location' in rp.headers:
            location = rp.headers['location']
            if AUTH_SERVICE_URL in location:
                location = location.replace(AUTH_SERVICE_URL, '/auth')
            response.headers['location'] = location

        if 'set-cookie' in rp.headers:
            response.headers['set-cookie'] = rp.headers['set-cookie']

        return response