"""Generated from Smithy shape ``com.amazonaws.dynamodb#BatchGetRequestMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb.types.keys_and_attributes
    import capo_dynamodb.types.table_arn

BatchGetRequestMap: TypeAlias = dict[
    "capo_dynamodb.types.table_arn.TableArn",
    "capo_dynamodb.types.keys_and_attributes.KeysAndAttributes",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(input_to_serialize: BatchGetRequestMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_dynamodb.types.keys_and_attributes

        out[key] = capo_dynamodb.types.keys_and_attributes._serialize_aws_json_1_0(
            value
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> BatchGetRequestMap:
    out: BatchGetRequestMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_dynamodb.types.keys_and_attributes

        out[key] = capo_dynamodb.types.keys_and_attributes._deserialize_aws_json_1_0(
            value
        )
    return out
