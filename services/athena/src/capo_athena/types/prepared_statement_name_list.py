"""Generated from Smithy shape ``com.amazonaws.athena#PreparedStatementNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.statement_name

PreparedStatementNameList: TypeAlias = list[
    "capo_athena.types.statement_name.StatementName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PreparedStatementNameList) -> list:
    return list(value)
