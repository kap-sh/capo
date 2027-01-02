"""Generated from Smithy shape ``com.amazonaws.gamelift#QueueArnsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.arn_string_model

QueueArnsList: TypeAlias = list["capo_gamelift.types.arn_string_model.ArnStringModel"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: QueueArnsList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> QueueArnsList:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: QueueArnsList) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> QueueArnsList:
    return [item for item in data if item is not None]
