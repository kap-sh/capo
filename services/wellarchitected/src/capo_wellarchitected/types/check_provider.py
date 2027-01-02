"""Generated from Smithy shape ``com.amazonaws.wellarchitected#CheckProvider``."""

from typing import Literal, TypeAlias, cast

CheckProvider: TypeAlias = Literal["TRUSTED_ADVISOR",]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> CheckProvider:
    return cast(CheckProvider, data)
