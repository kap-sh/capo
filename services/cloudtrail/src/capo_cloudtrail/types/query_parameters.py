"""Generated from Smithy shape ``com.amazonaws.cloudtrail#QueryParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.query_parameter

QueryParameters: TypeAlias = list[
    "capo_cloudtrail.types.query_parameter.QueryParameter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: QueryParameters) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> QueryParameters:
    return [item for item in data if item is not None]
