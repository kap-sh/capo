"""Generated from Smithy shape ``com.amazonaws.rtbfabric#FailureMode``."""

from typing import Literal, TypeAlias, cast

"""<p>What the flow does when the module fails or times out.</p>"""
FailureMode: TypeAlias = Literal[
    "OPEN",
    "CLOSED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FailureMode) -> str:
    return value


def _deserialize_json(data: str) -> FailureMode:
    return cast(FailureMode, data)
