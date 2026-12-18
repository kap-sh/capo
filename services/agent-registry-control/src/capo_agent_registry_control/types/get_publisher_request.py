"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#GetPublisherRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.publisher_identifier_arn


class GetPublisherRequest(TypedDict, closed=True):
    publisher_arn: "capo_agent_registry_control.types.publisher_identifier_arn.PublisherIdentifierArn"
    """<p>The Amazon Resource Name (ARN) of the publisher to get.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetPublisherRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetPublisherRequest:
    out: GetPublisherRequest = {}  # type: ignore[typeddict-item]
    if data.get("publisherArn") is not None:
        out["publisher_arn"] = data["publisherArn"]
    else:
        out["publisher_arn"] = ""
    return out
