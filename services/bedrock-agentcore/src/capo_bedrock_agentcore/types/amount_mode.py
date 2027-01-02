"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#AmountMode``."""

from typing import Literal, TypeAlias, cast

"""<p>Specifies how the service interprets the total amount of a payment intent.</p>"""
AmountMode: TypeAlias = Literal[
    "EXACT",
    "UPTO",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AmountMode) -> str:
    return value


def _deserialize_json(data: str) -> AmountMode:
    return cast(AmountMode, data)
