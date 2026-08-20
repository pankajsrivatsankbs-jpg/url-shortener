from pydantic import AnyHttpUrl, BaseModel


class URLCreate(BaseModel):
    url: AnyHttpUrl


class URLResponse(BaseModel):
    short_code: str
    short_url: str
    original_url: AnyHttpUrl