"""Generated from Smithy shape ``com.amazonaws.kiroadmin#DeletionScope``."""

from typing import Literal, TypeAlias

"""The scope of a DeleteAssignment request."""
DeletionScope: TypeAlias = Literal[
    "PRINCIPAL",
    "RECONCILE_STALE",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeletionScope) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeletionScope) -> str:
    return value
