"""Generated from Smithy shape ``com.amazonaws.sesv2#HealthVitalName``."""

from typing import Literal, TypeAlias, cast

HealthVitalName: TypeAlias = Literal[
    "READINESS",
    "DELIVERY",
    "ENGAGEMENT",
]


# --- restJson1 ser/de ---
def serialize_json(value: HealthVitalName) -> str:
    return value


def deserialize_json(data: str) -> HealthVitalName:
    return cast(HealthVitalName, data)
