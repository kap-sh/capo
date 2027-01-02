"""Generated from Smithy shape ``com.amazonaws.quicksight#ServiceType``."""

from typing import Literal, TypeAlias, cast

ServiceType: TypeAlias = Literal[
    "REDSHIFT",
    "QBUSINESS",
    "ATHENA",
    "GLUE_DATA_CATALOG",
    "KIRO",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ServiceType) -> str:
    return value


def _deserialize_json(data: str) -> ServiceType:
    return cast(ServiceType, data)
