"""Generated from Smithy shape ``com.amazonaws.lightsail#ContainerServiceLogEventList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.container_service_log_event

ContainerServiceLogEventList: TypeAlias = list[
    "capo_lightsail.types.container_service_log_event.ContainerServiceLogEvent"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ContainerServiceLogEventList:
    import capo_lightsail.types.container_service_log_event

    out: ContainerServiceLogEventList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.container_service_log_event._deserialize_aws_json_1_1(
                item
            )
        )
    return out
