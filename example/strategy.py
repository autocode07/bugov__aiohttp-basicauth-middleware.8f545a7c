import asyncio
from aiohttp import web
from aiohttp_basicauth_middleware import basic_auth_middleware
from aiohttp_basicauth_middleware.strategy import BaseStrategy


class SkipOptionsStrategy(BaseStrategy):
    async def check(self):
        if self.request.method == 'OPTIONS':
            return await self.handler(self.request)

        return await super().check()


def hello(request):
    return web.Response(text='Hello')


async def world(request):
    return web.Response(text='world')


def get_app(loop, auth_dict=None):
    """TODO: Implement this function"""
    app = web.Application()
    
    # Add routes
    app.router.add_get('/', hello)
    app.router.add_get('/world', world)
    
    # Add basic auth middleware if auth_dict is provided
    if auth_dict:
        auth_middleware = basic_auth_middleware(
            auth_dict,
            strategy=SkipOptionsStrategy
        )
        app.middlewares.append(auth_middleware)
    
    return app


if __name__ == '__main__':
    loop = asyncio.get_event_loop()
    web.run_app(get_app(loop))
