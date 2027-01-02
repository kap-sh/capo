"""Generated from Smithy shape ``com.amazonaws.signer#Category``."""

from typing import Literal, TypeAlias, cast

Category: TypeAlias = Literal["AWSIoT",]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> Category:
    return cast(Category, data)
