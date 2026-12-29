from pathlib import Path
from typing import Annotated

from fastapi import Depends, FastAPI, Form, HTTPException, Request
from fastapi import Path as FastAPIPath
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession
from starlette.middleware.sessions import SessionMiddleware

from page_analyzer.db import get_session
from page_analyzer.flash import add_flash, pop_flash_messages
from page_analyzer.models import Url
from page_analyzer.settings import settings
from page_analyzer.utils import validate_address

app = FastAPI()
BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=BASE_DIR / "templates")
app.add_middleware(SessionMiddleware, secret_key=settings.secret_key)
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")


@app.get("/", name="index")
def url_get(request: Request):
    messages = pop_flash_messages(request)

    return templates.TemplateResponse(
        request,
        "index.html",
        {"messages": messages}
    )

@app.post("/urls", name="urls_create")
async def urls_create(
    request: Request,
    url: Annotated[str, Form()],
    session: Annotated[AsyncSession, Depends(get_session)],
):
    normalized_address = validate_address(url)

    if normalized_address is None:
        add_flash(request, "Некорректный URL", "error")
        messages = pop_flash_messages(request)
        return templates.TemplateResponse(
            request,
            "index.html",
            {"messages": messages},
            status_code=422
        )
    else:
        result_urls = await session.exec(
            select(Url).where(Url.name == normalized_address)
            )
        result_url = result_urls.first()
        
        if result_url is not None:
            add_flash(request, "Страница уже существует", "info")
            return RedirectResponse(
                url=f"/urls/{result_url.id}",
                status_code=303
            )
        else:
            new_url = Url(name=normalized_address)
            session.add(new_url)
            await session.commit()
            await session.refresh(new_url)

            add_flash(request, "Страница успешно добавлена", "success")

            return RedirectResponse(
                url=f"/urls/{new_url.id}",
                status_code=303
            )

@app.get("/urls", name="urls_list")
async def urls_list(
    request: Request,
    session: Annotated[AsyncSession, Depends(get_session)]
):
    urls = await session.exec(select(Url).order_by(Url.id.desc()))
    all_urls = urls.all()
    messages = pop_flash_messages(request)

    return templates.TemplateResponse(
        request,
        "urls.html",
        {"urls": all_urls, "messages": messages}
    )

@app.get("/urls/{id}", name="url_show")
async def url_show(
    id: Annotated[int, FastAPIPath(gt=0)],
    request: Request,
    session: Annotated[AsyncSession, Depends(get_session)]
):
    url = await session.exec(select(Url).where(Url.id == id))
    url = url.first()
    if url is None:
        raise HTTPException(
            status_code=404,
            detail="Not Found"
        )

    messages = pop_flash_messages(request)
    return templates.TemplateResponse(
        request,
        "url.html",
        {"url": url, "messages": messages, "checks": []}
    )