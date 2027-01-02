"""Generated from Smithy shape ``com.amazonaws.textract#LineItemGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_textract.types.line_item_group

LineItemGroupList: TypeAlias = list["capo_textract.types.line_item_group.LineItemGroup"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LineItemGroupList:
    import capo_textract.types.line_item_group

    out: LineItemGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.line_item_group._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> LineItemGroupList:
    import capo_textract.types.line_item_group

    out: LineItemGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.line_item_group._deserialize_cbor(item))
    return out
