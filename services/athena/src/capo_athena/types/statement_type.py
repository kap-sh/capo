"""Generated from Smithy shape ``com.amazonaws.athena#StatementType``."""

from typing import Literal, TypeAlias, cast

StatementType: TypeAlias = Literal[
    "DDL",
    "DML",
    "UTILITY",
]


# --- restJson1 ser/de ---
def serialize_json(value: StatementType) -> str:
    return value


def deserialize_json(data: str) -> StatementType:
    return cast(StatementType, data)
