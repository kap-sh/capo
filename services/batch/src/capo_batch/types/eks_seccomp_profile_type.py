"""Generated from Smithy shape ``com.amazonaws.batch#EksSeccompProfileType``."""

from typing import Literal, TypeAlias, cast

EksSeccompProfileType: TypeAlias = Literal[
    "RuntimeDefault",
    "Localhost",
    "Unconfined",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EksSeccompProfileType) -> str:
    return value


def _deserialize_json(data: str) -> EksSeccompProfileType:
    return cast(EksSeccompProfileType, data)
