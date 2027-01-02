"""Generated from Smithy shape ``com.amazonaws.bedrockagent#CustomControlMethod``."""

from typing import Literal, TypeAlias, cast

CustomControlMethod: TypeAlias = Literal["RETURN_CONTROL",]


# --- restJson1 ser/de ---
def _serialize_json(value: CustomControlMethod) -> str:
    return value


def _deserialize_json(data: str) -> CustomControlMethod:
    return cast(CustomControlMethod, data)
