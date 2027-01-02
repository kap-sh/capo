"""Generated from Smithy shape ``com.amazonaws.workspaces#DedicatedTenancySupportResultEnum``."""

from typing import Literal, TypeAlias, cast

DedicatedTenancySupportResultEnum: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> DedicatedTenancySupportResultEnum:
    return cast(DedicatedTenancySupportResultEnum, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> DedicatedTenancySupportResultEnum:
    return cast(DedicatedTenancySupportResultEnum, data)
