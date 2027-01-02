"""Generated from Smithy shape ``com.amazonaws.cloudhsmv2#Strings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudhsm_v2.types.string

Strings: TypeAlias = list["capo_cloudhsm_v2.types.string.String"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Strings) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Strings) -> list:
    return list(value)
