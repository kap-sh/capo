"""Generated from Smithy shape ``com.amazonaws.apiportal#PublishStatus``."""

from typing import Literal, TypeAlias, cast

PublishStatus: TypeAlias = Literal[
    "PUBLISHED",
    "PUBLISH_IN_PROGRESS",
    "PUBLISH_FAILED",
    "DISABLE_IN_PROGRESS",
    "DISABLE_FAILED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> PublishStatus:
    return cast(PublishStatus, data)
