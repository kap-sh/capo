"""Generated from Smithy shape ``com.amazonaws.comprehendmedical#EntityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehendmedical.types.entity

EntityList: TypeAlias = list["capo_comprehendmedical.types.entity.Entity"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EntityList:
    import capo_comprehendmedical.types.entity

    out: EntityList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_comprehendmedical.types.entity._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> EntityList:
    import capo_comprehendmedical.types.entity

    out: EntityList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_comprehendmedical.types.entity._deserialize_cbor(item))
    return out
