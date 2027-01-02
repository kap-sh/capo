"""Generated from Smithy shape ``com.amazonaws.ecs#InstanceHealthCheckResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.instance_health_check_result

InstanceHealthCheckResultList: TypeAlias = list[
    "capo_ecs.types.instance_health_check_result.InstanceHealthCheckResult"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InstanceHealthCheckResultList:
    import capo_ecs.types.instance_health_check_result

    out: InstanceHealthCheckResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecs.types.instance_health_check_result._deserialize_aws_json_1_1(item)
        )
    return out
