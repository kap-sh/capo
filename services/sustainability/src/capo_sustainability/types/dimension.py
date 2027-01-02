"""Generated from Smithy shape ``com.amazonaws.sustainability#Dimension``."""

from typing import Literal, TypeAlias, cast

"""<p>Specifies the dimensions available for grouping and filtering environmental impact data.</p>"""
Dimension: TypeAlias = Literal[
    "USAGE_ACCOUNT_ID",
    "REGION",
    "SERVICE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Dimension) -> str:
    return value


def _deserialize_json(data: str) -> Dimension:
    return cast(Dimension, data)
