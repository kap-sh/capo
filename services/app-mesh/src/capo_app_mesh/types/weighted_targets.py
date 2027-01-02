"""Generated from Smithy shape ``com.amazonaws.appmesh#WeightedTargets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_app_mesh.types.weighted_target

WeightedTargets: TypeAlias = list["capo_app_mesh.types.weighted_target.WeightedTarget"]


# --- restJson1 ser/de ---
def _serialize_json(value: WeightedTargets) -> list:
    import capo_app_mesh.types.weighted_target

    out: list = []
    for item in value:
        out.append(capo_app_mesh.types.weighted_target._serialize_json(item))
    return out


def _deserialize_json(data: list) -> WeightedTargets:
    import capo_app_mesh.types.weighted_target

    out: WeightedTargets = []
    for item in data:
        if item is None:
            continue
        out.append(capo_app_mesh.types.weighted_target._deserialize_json(item))
    return out
