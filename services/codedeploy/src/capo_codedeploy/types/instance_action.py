"""Generated from Smithy shape ``com.amazonaws.codedeploy#InstanceAction``."""

from typing import Literal, TypeAlias, cast

InstanceAction: TypeAlias = Literal[
    "TERMINATE",
    "KEEP_ALIVE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InstanceAction) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> InstanceAction:
    return cast(InstanceAction, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: InstanceAction) -> str:
    return value


def _deserialize_cbor(data: str) -> InstanceAction:
    return cast(InstanceAction, data)
