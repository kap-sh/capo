"""Generated from Smithy shape ``com.amazonaws.comprehend#ListOfPiiEntities``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.pii_entity

ListOfPiiEntities: TypeAlias = list["capo_comprehend.types.pii_entity.PiiEntity"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListOfPiiEntities:
    import capo_comprehend.types.pii_entity

    out: ListOfPiiEntities = []
    for item in data:
        if item is None:
            continue
        out.append(capo_comprehend.types.pii_entity._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ListOfPiiEntities:
    import capo_comprehend.types.pii_entity

    out: ListOfPiiEntities = []
    for item in data:
        if item is None:
            continue
        out.append(capo_comprehend.types.pii_entity._deserialize_cbor(item))
    return out
