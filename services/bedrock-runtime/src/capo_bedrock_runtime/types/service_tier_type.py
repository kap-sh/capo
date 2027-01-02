"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#ServiceTierType``."""

from typing import Literal, TypeAlias, cast

ServiceTierType: TypeAlias = Literal[
    "priority",
    "default",
    "flex",
    "reserved",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ServiceTierType) -> str:
    return value


def _deserialize_json(data: str) -> ServiceTierType:
    return cast(ServiceTierType, data)
