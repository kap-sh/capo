"""Generated from Smithy shape ``com.amazonaws.athena#PreparedStatementsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.prepared_statement_summary

PreparedStatementsList: TypeAlias = list[
    "capo_athena.types.prepared_statement_summary.PreparedStatementSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PreparedStatementsList:
    import capo_athena.types.prepared_statement_summary

    out: PreparedStatementsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.prepared_statement_summary._deserialize_json(item))
    return out
