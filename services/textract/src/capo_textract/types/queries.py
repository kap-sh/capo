"""Generated from Smithy shape ``com.amazonaws.textract#Queries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_textract.types.query

Queries: TypeAlias = list["capo_textract.types.query.Query"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Queries) -> list:
    import capo_textract.types.query

    out: list = []
    for item in value:
        out.append(capo_textract.types.query._serialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Queries) -> list:
    import capo_textract.types.query

    out: list = []
    for item in value:
        out.append(capo_textract.types.query._serialize_cbor(item))
    return out
