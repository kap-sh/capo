"""Generated from Smithy shape ``com.amazonaws.fms#IdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fms.types.identifier

IdentifierList: TypeAlias = list["capo_fms.types.identifier.Identifier"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IdentifierList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IdentifierList) -> list:
    return list(value)
