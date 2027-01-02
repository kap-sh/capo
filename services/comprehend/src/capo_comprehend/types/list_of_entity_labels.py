"""Generated from Smithy shape ``com.amazonaws.comprehend#ListOfEntityLabels``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.entity_label

ListOfEntityLabels: TypeAlias = list["capo_comprehend.types.entity_label.EntityLabel"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListOfEntityLabels:
    import capo_comprehend.types.entity_label

    out: ListOfEntityLabels = []
    for item in data:
        if item is None:
            continue
        out.append(capo_comprehend.types.entity_label._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ListOfEntityLabels:
    import capo_comprehend.types.entity_label

    out: ListOfEntityLabels = []
    for item in data:
        if item is None:
            continue
        out.append(capo_comprehend.types.entity_label._deserialize_cbor(item))
    return out
