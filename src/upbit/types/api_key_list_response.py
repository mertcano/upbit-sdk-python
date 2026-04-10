
from typing import List
from typing_extensions import TypeAlias

from .._models import BaseModel

__all__ = ["APIKeyListResponse", "APIKeyListResponseItem"]


class APIKeyListResponseItem(BaseModel):
    access_key: str
    """Access key of the API key."""

    expire_at: str
    """Expiration timestamp of the access key.

    [Format] yyyy-MM-dd'T'HH:mm:ss+09:00
    """


APIKeyListResponse: TypeAlias = List[APIKeyListResponseItem]
