"""Generated from Smithy shape ``com.amazonaws.amplifygen3#RefreshTokenStrategy``."""

from typing import Literal, TypeAlias, cast

RefreshTokenStrategy: TypeAlias = Literal[
    "OFFLINE_ACCESS_SCOPE",
    "NO_SCOPE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RefreshTokenStrategy) -> str:
    return value


def _deserialize_json(data: str) -> RefreshTokenStrategy:
    return cast(RefreshTokenStrategy, data)
