"""Generated from Smithy shape ``com.amazonaws.athena#UnprocessedPreparedStatementNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.unprocessed_prepared_statement_name

UnprocessedPreparedStatementNameList: TypeAlias = list[
    "capo_athena.types.unprocessed_prepared_statement_name.UnprocessedPreparedStatementName"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UnprocessedPreparedStatementNameList:
    import capo_athena.types.unprocessed_prepared_statement_name

    out: UnprocessedPreparedStatementNameList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_athena.types.unprocessed_prepared_statement_name._deserialize_json(
                item
            )
        )
    return out
