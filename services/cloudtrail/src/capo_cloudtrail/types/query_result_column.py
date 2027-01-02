"""Generated from Smithy shape ``com.amazonaws.cloudtrail#QueryResultColumn``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.query_result_key
    import capo_cloudtrail.types.query_result_value

QueryResultColumn: TypeAlias = dict[
    "capo_cloudtrail.types.query_result_key.QueryResultKey",
    "capo_cloudtrail.types.query_result_value.QueryResultValue",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> QueryResultColumn:
    out: QueryResultColumn = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
