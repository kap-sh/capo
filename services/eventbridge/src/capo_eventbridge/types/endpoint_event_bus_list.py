"""Generated from Smithy shape ``com.amazonaws.eventbridge#EndpointEventBusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eventbridge.types.endpoint_event_bus

EndpointEventBusList: TypeAlias = list[
    "capo_eventbridge.types.endpoint_event_bus.EndpointEventBus"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EndpointEventBusList) -> list:
    import capo_eventbridge.types.endpoint_event_bus

    out: list = []
    for item in value:
        out.append(
            capo_eventbridge.types.endpoint_event_bus._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> EndpointEventBusList:
    import capo_eventbridge.types.endpoint_event_bus

    out: EndpointEventBusList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_eventbridge.types.endpoint_event_bus._deserialize_aws_json_1_1(item)
        )
    return out
