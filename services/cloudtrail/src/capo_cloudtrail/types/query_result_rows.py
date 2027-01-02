"""Generated from Smithy shape ``com.amazonaws.cloudtrail#QueryResultRows``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.query_result_row

QueryResultRows: TypeAlias = list[
    "capo_cloudtrail.types.query_result_row.QueryResultRow"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> QueryResultRows:
    import capo_cloudtrail.types.query_result_row

    out: QueryResultRows = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudtrail.types.query_result_row._deserialize_aws_json_1_1(item)
        )
    return out
