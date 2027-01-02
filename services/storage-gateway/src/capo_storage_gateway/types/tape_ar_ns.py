"""Generated from Smithy shape ``com.amazonaws.storagegateway#TapeARNs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_storage_gateway.types.tape_arn

TapeARNs: TypeAlias = list["capo_storage_gateway.types.tape_arn.TapeARN"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TapeARNs) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> TapeARNs:
    return [item for item in data if item is not None]
