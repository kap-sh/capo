"""Generated from Smithy shape ``com.amazonaws.textract#SplitDocumentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_textract.types.split_document

SplitDocumentList: TypeAlias = list["capo_textract.types.split_document.SplitDocument"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SplitDocumentList:
    import capo_textract.types.split_document

    out: SplitDocumentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.split_document._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> SplitDocumentList:
    import capo_textract.types.split_document

    out: SplitDocumentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.split_document._deserialize_cbor(item))
    return out
