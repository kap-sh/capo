"""Generated from Smithy shape ``com.amazonaws.shield#AutoRenew``."""

from typing import Literal, TypeAlias, cast

AutoRenew: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AutoRenew) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> AutoRenew:
    return cast(AutoRenew, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AutoRenew) -> str:
    return value


def _deserialize_cbor(data: str) -> AutoRenew:
    return cast(AutoRenew, data)
