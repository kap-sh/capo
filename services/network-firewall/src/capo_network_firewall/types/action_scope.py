"""Generated from Smithy shape ``com.amazonaws.networkfirewall#ActionScope``."""

from typing import Literal, TypeAlias, cast

ActionScope: TypeAlias = Literal[
    "FLOW",
    "TX",
    "HOOK",
    "PACKET",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ActionScope) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> ActionScope:
    return cast(ActionScope, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ActionScope) -> str:
    return value


def _deserialize_cbor(data: str) -> ActionScope:
    return cast(ActionScope, data)
