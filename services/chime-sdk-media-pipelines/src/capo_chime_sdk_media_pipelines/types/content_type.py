"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#ContentType``."""

from typing import Literal, TypeAlias, cast

ContentType: TypeAlias = Literal["PII",]


# --- restJson1 ser/de ---
def _serialize_json(value: ContentType) -> str:
    return value


def _deserialize_json(data: str) -> ContentType:
    return cast(ContentType, data)
