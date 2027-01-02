"""Generated from Smithy shape ``com.amazonaws.dynamodb#WriteRequests``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb.types.write_request

WriteRequests: TypeAlias = list["capo_dynamodb.types.write_request.WriteRequest"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: WriteRequests) -> list:
    import capo_dynamodb.types.write_request

    out: list = []
    for item in value:
        out.append(capo_dynamodb.types.write_request._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> WriteRequests:
    import capo_dynamodb.types.write_request

    out: WriteRequests = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dynamodb.types.write_request._deserialize_aws_json_1_0(item))
    return out
