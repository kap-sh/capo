"""Generated from Smithy shape ``com.amazonaws.ecs#ServiceEvents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.service_event

ServiceEvents: TypeAlias = list["capo_ecs.types.service_event.ServiceEvent"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ServiceEvents:
    import capo_ecs.types.service_event

    out: ServiceEvents = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecs.types.service_event._deserialize_aws_json_1_1(item))
    return out
