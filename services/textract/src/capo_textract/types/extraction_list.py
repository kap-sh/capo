"""Generated from Smithy shape ``com.amazonaws.textract#ExtractionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_textract.types.extraction

ExtractionList: TypeAlias = list["capo_textract.types.extraction.Extraction"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ExtractionList:
    import capo_textract.types.extraction

    out: ExtractionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.extraction._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ExtractionList:
    import capo_textract.types.extraction

    out: ExtractionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.extraction._deserialize_cbor(item))
    return out
