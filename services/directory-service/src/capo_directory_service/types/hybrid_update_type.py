"""Generated from Smithy shape ``com.amazonaws.directoryservice#HybridUpdateType``."""

from typing import Literal, TypeAlias

HybridUpdateType: TypeAlias = Literal[
    "SelfManagedInstances",
    "HybridAdministratorAccount",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HybridUpdateType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: HybridUpdateType) -> str:
    return value
