"""Generated from Smithy shape ``com.amazonaws.mediaconvert#CmafClientCache``."""

from typing import Literal, TypeAlias, cast

"""Disable this setting only when your workflow requires the #EXT-X-ALLOW-CACHE:no tag. Otherwise, keep the default value Enabled and control caching in your video distribution set up. For example, use the Cache-Control http header."""
CmafClientCache: TypeAlias = Literal[
    "DISABLED",
    "ENABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CmafClientCache) -> str:
    return value


def _deserialize_json(data: str) -> CmafClientCache:
    return cast(CmafClientCache, data)
