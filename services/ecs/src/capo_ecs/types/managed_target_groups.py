"""Generated from Smithy shape ``com.amazonaws.ecs#ManagedTargetGroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.managed_target_group

ManagedTargetGroups: TypeAlias = list[
    "capo_ecs.types.managed_target_group.ManagedTargetGroup"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ManagedTargetGroups:
    import capo_ecs.types.managed_target_group

    out: ManagedTargetGroups = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecs.types.managed_target_group._deserialize_aws_json_1_1(item))
    return out
