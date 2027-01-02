"""Generated from Smithy shape ``com.amazonaws.textract#Adapters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_textract.types.adapter

Adapters: TypeAlias = list["capo_textract.types.adapter.Adapter"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Adapters) -> list:
    import capo_textract.types.adapter

    out: list = []
    for item in value:
        out.append(capo_textract.types.adapter._serialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Adapters) -> list:
    import capo_textract.types.adapter

    out: list = []
    for item in value:
        out.append(capo_textract.types.adapter._serialize_cbor(item))
    return out
