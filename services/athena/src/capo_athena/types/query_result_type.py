"""Generated from Smithy shape ``com.amazonaws.athena#QueryResultType``."""

from typing import Literal, TypeAlias, cast

QueryResultType: TypeAlias = Literal[
    "DATA_MANIFEST",
    "DATA_ROWS",
]


# --- restJson1 ser/de ---
def serialize_json(value: QueryResultType) -> str:
    return value


def deserialize_json(data: str) -> QueryResultType:
    return cast(QueryResultType, data)
