"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEventsEndpointEventBusesDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsEventsEndpointEventBusesDetails(TypedDict, closed=True):
    event_bus_arn: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The Amazon Resource Name (ARN) of the event bus that the endpoint is associated with.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEventsEndpointEventBusesDetails) -> dict:
    out: dict = {}
    if "event_bus_arn" in value:
        out["EventBusArn"] = value["event_bus_arn"]
    return out


def _deserialize_json(data: dict) -> AwsEventsEndpointEventBusesDetails:
    out: AwsEventsEndpointEventBusesDetails = {}  # type: ignore[typeddict-item]
    if data.get("EventBusArn") is not None:
        out["event_bus_arn"] = data["EventBusArn"]
    return out
