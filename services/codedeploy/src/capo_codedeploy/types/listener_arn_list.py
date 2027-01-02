"""Generated from Smithy shape ``com.amazonaws.codedeploy#ListenerArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codedeploy.types.listener_arn

ListenerArnList: TypeAlias = list["capo_codedeploy.types.listener_arn.ListenerArn"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListenerArnList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ListenerArnList:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListenerArnList) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> ListenerArnList:
    return [item for item in data if item is not None]
