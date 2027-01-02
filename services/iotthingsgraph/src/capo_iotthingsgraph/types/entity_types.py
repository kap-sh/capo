"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#EntityTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.entity_type

EntityTypes: TypeAlias = list["capo_iotthingsgraph.types.entity_type.EntityType"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EntityTypes) -> list:
    import capo_iotthingsgraph.types.entity_type

    out: list = []
    for item in value:
        out.append(capo_iotthingsgraph.types.entity_type._serialize_aws_json_1_1(item))
    return out
