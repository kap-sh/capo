"""Generated from Smithy shape ``com.amazonaws.textract#LineItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_textract.types.line_item_fields

LineItemList: TypeAlias = list["capo_textract.types.line_item_fields.LineItemFields"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LineItemList:
    import capo_textract.types.line_item_fields

    out: LineItemList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.line_item_fields._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> LineItemList:
    import capo_textract.types.line_item_fields

    out: LineItemList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.line_item_fields._deserialize_cbor(item))
    return out
