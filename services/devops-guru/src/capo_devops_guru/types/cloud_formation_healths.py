"""Generated from Smithy shape ``com.amazonaws.devopsguru#CloudFormationHealths``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.cloud_formation_health

CloudFormationHealths: TypeAlias = list[
    "capo_devops_guru.types.cloud_formation_health.CloudFormationHealth"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CloudFormationHealths:
    import capo_devops_guru.types.cloud_formation_health

    out: CloudFormationHealths = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_devops_guru.types.cloud_formation_health._deserialize_json(item)
        )
    return out
