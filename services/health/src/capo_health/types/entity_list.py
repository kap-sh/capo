"""Generated from Smithy shape ``com.amazonaws.health#EntityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.affected_entity

EntityList: TypeAlias = list["capo_health.types.affected_entity.AffectedEntity"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EntityList:
    import capo_health.types.affected_entity

    out: EntityList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_health.types.affected_entity._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> EntityList:
    import capo_health.types.affected_entity

    out: EntityList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_health.types.affected_entity._deserialize_cbor(item))
    return out
