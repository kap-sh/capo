"""Generated from Smithy shape ``com.amazonaws.comprehend#ListOfClasses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.document_class

ListOfClasses: TypeAlias = list["capo_comprehend.types.document_class.DocumentClass"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListOfClasses:
    import capo_comprehend.types.document_class

    out: ListOfClasses = []
    for item in data:
        if item is None:
            continue
        out.append(capo_comprehend.types.document_class._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ListOfClasses:
    import capo_comprehend.types.document_class

    out: ListOfClasses = []
    for item in data:
        if item is None:
            continue
        out.append(capo_comprehend.types.document_class._deserialize_cbor(item))
    return out
