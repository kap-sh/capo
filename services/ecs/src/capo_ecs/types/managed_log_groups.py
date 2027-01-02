"""Generated from Smithy shape ``com.amazonaws.ecs#ManagedLogGroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.managed_log_group

ManagedLogGroups: TypeAlias = list["capo_ecs.types.managed_log_group.ManagedLogGroup"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ManagedLogGroups:
    import capo_ecs.types.managed_log_group

    out: ManagedLogGroups = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecs.types.managed_log_group._deserialize_aws_json_1_1(item))
    return out
