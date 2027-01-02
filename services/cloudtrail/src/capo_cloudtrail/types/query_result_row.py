"""Generated from Smithy shape ``com.amazonaws.cloudtrail#QueryResultRow``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.query_result_column

QueryResultRow: TypeAlias = list[
    "capo_cloudtrail.types.query_result_column.QueryResultColumn"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> QueryResultRow:
    import capo_cloudtrail.types.query_result_column

    out: QueryResultRow = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudtrail.types.query_result_column._deserialize_aws_json_1_1(item)
        )
    return out
