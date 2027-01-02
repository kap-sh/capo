"""Generated from Smithy shape ``com.amazonaws.codepipeline#ActionOwner``."""

from typing import Literal, TypeAlias, cast

ActionOwner: TypeAlias = Literal[
    "AWS",
    "ThirdParty",
    "Custom",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ActionOwner) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> ActionOwner:
    return cast(ActionOwner, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ActionOwner) -> str:
    return value


def _deserialize_cbor(data: str) -> ActionOwner:
    return cast(ActionOwner, data)
