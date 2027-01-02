"""Generated from Smithy shape ``com.amazonaws.comprehend#ListOfTextSegments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.text_segment

ListOfTextSegments: TypeAlias = list["capo_comprehend.types.text_segment.TextSegment"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListOfTextSegments) -> list:
    import capo_comprehend.types.text_segment

    out: list = []
    for item in value:
        out.append(capo_comprehend.types.text_segment._serialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListOfTextSegments) -> list:
    import capo_comprehend.types.text_segment

    out: list = []
    for item in value:
        out.append(capo_comprehend.types.text_segment._serialize_cbor(item))
    return out
