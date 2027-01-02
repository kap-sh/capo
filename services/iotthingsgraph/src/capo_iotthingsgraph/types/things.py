"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#Things``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.thing

Things: TypeAlias = list["capo_iotthingsgraph.types.thing.Thing"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Things:
    import capo_iotthingsgraph.types.thing

    out: Things = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotthingsgraph.types.thing._deserialize_aws_json_1_1(item))
    return out
