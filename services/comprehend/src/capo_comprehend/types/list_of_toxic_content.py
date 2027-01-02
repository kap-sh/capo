"""Generated from Smithy shape ``com.amazonaws.comprehend#ListOfToxicContent``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.toxic_content

ListOfToxicContent: TypeAlias = list["capo_comprehend.types.toxic_content.ToxicContent"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListOfToxicContent:
    import capo_comprehend.types.toxic_content

    out: ListOfToxicContent = []
    for item in data:
        if item is None:
            continue
        out.append(capo_comprehend.types.toxic_content._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ListOfToxicContent:
    import capo_comprehend.types.toxic_content

    out: ListOfToxicContent = []
    for item in data:
        if item is None:
            continue
        out.append(capo_comprehend.types.toxic_content._deserialize_cbor(item))
    return out
