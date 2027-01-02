"""Generated from Smithy shape ``com.amazonaws.ecs#Services``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.service

Services: TypeAlias = list["capo_ecs.types.service.Service"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Services:
    import capo_ecs.types.service

    out: Services = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecs.types.service._deserialize_aws_json_1_1(item))
    return out
