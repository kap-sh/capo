"""Generated from Smithy shape ``com.amazonaws.connect#EventPosition``."""

from typing import Literal, TypeAlias, cast

"""<p>The position of a related row within a <code>SingleEventSelection</code>. Valid values: <code>FIRST</code> | <code>LAST</code>. <code>FIRST</code> is the row with the lowest position value, such as the earliest timestamp. <code>LAST</code> is the row with the highest position value, such as the latest timestamp.</p>"""
EventPosition: TypeAlias = Literal[
    "FIRST",
    "LAST",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EventPosition) -> str:
    return value


def _deserialize_json(data: str) -> EventPosition:
    return cast(EventPosition, data)
