"""Generated from Smithy shape ``com.amazonaws.lexruntimeservice#ContentType``."""

from typing import Literal, TypeAlias, cast

ContentType: TypeAlias = Literal["application/vnd.amazonaws.card.generic",]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ContentType:
    return cast(ContentType, data)
