"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#DeletePublisherRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.publisher_identifier_arn


class DeletePublisherRequest(TypedDict, closed=True):
    publisher_arn: "capo_agent_registry_control.types.publisher_identifier_arn.PublisherIdentifierArn"
    """<p>The Amazon Resource Name (ARN) of the publisher to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeletePublisherRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeletePublisherRequest:
    out: DeletePublisherRequest = {}  # type: ignore[typeddict-item]
    if data.get("publisherArn") is not None:
        out["publisher_arn"] = data["publisherArn"]
    else:
        out["publisher_arn"] = ""
    return out
