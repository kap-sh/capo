"""Generated from Smithy shape ``com.amazonaws.rdsdata#SqlStatementResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rds_data.types.sql_statement_result

SqlStatementResults: TypeAlias = list[
    "capo_rds_data.types.sql_statement_result.SqlStatementResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SqlStatementResults:
    import capo_rds_data.types.sql_statement_result

    out: SqlStatementResults = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rds_data.types.sql_statement_result._deserialize_json(item))
    return out
