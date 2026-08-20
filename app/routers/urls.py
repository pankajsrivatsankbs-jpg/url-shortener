import secrets
import string

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import RedirectResponse
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import URL
from app.schemas import URLCreate, URLResponse


router = APIRouter()


def generate_short_code(length: int = 6) -> str:
    characters = string.ascii_letters + string.digits
    return "".join(secrets.choice(characters) for _ in range(length))


@router.post(
    "/shorten",
    response_model=URLResponse,
    status_code=status.HTTP_201_CREATED,
)
async def shorten_url(
    url_data: URLCreate,
    db: AsyncSession = Depends(get_db),
):
    short_code = generate_short_code()

    while True:
        result = await db.execute(
            select(URL).where(URL.short_code == short_code)
        )

        if result.scalar_one_or_none() is None:
            break

        short_code = generate_short_code()

    new_url = URL(
        original_url=str(url_data.url),
        short_code=short_code,
    )

    db.add(new_url)
    await db.commit()
    await db.refresh(new_url)

    return URLResponse(
        short_code=new_url.short_code,
        short_url=f"http://localhost:8000/{new_url.short_code}",
        original_url=new_url.original_url,
    )


@router.get("/{short_code}")
async def redirect_to_original(
    short_code: str,
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(URL).where(URL.short_code == short_code)
    )

    url = result.scalar_one_or_none()

    if url is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Short URL not found",
        )

    return RedirectResponse(
        url=url.original_url,
        status_code=status.HTTP_307_TEMPORARY_REDIRECT,
    )