"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEventsEndpointEventBusesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_events_endpoint_event_buses_details

AwsEventsEndpointEventBusesList: TypeAlias = list[
    "capo_securityhub.types.aws_events_endpoint_event_buses_details.AwsEventsEndpointEventBusesDetails"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEventsEndpointEventBusesList) -> list:
    import capo_securityhub.types.aws_events_endpoint_event_buses_details

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_events_endpoint_event_buses_details._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsEventsEndpointEventBusesList:
    import capo_securityhub.types.aws_events_endpoint_event_buses_details

    out: AwsEventsEndpointEventBusesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_events_endpoint_event_buses_details._deserialize_json(
                item
            )
        )
    return out
