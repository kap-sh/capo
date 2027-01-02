"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEventsEndpointReplicationConfigDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsEventsEndpointReplicationConfigDetails(TypedDict, closed=True):
    state: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The state of event replication.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEventsEndpointReplicationConfigDetails) -> dict:
    out: dict = {}
    if "state" in value:
        out["State"] = value["state"]
    return out


def _deserialize_json(data: dict) -> AwsEventsEndpointReplicationConfigDetails:
    out: AwsEventsEndpointReplicationConfigDetails = {}  # type: ignore[typeddict-item]
    if data.get("State") is not None:
        out["state"] = data["State"]
    return out
