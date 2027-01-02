"""Generated from Smithy shape ``com.amazonaws.athena#UnprocessedQueryExecutionIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.unprocessed_query_execution_id

UnprocessedQueryExecutionIdList: TypeAlias = list[
    "capo_athena.types.unprocessed_query_execution_id.UnprocessedQueryExecutionId"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UnprocessedQueryExecutionIdList:
    import capo_athena.types.unprocessed_query_execution_id

    out: UnprocessedQueryExecutionIdList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_athena.types.unprocessed_query_execution_id._deserialize_json(item)
        )
    return out
