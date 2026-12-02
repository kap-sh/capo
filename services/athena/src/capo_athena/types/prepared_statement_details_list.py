"""Generated from Smithy shape ``com.amazonaws.athena#PreparedStatementDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.prepared_statement

PreparedStatementDetailsList: TypeAlias = list[
    "capo_athena.types.prepared_statement.PreparedStatement"
]


# --- restJson1 ser/de ---
def serialize_json(value: PreparedStatementDetailsList) -> list:
    import capo_athena.types.prepared_statement

    out: list = []
    for item in value:
        out.append(capo_athena.types.prepared_statement.serialize_json(item))
    return out


def deserialize_json(data: list) -> PreparedStatementDetailsList:
    import capo_athena.types.prepared_statement

    out: PreparedStatementDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.prepared_statement.deserialize_json(item))
    return out
