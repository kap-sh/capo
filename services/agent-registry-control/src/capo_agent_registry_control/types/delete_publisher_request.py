"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#DeletePublisherRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.publisher_identifier_arn


class DeletePublisherRequest(TypedDict, closed=True):
    publisher_arn: "capo_agent_registry_control.types.publisher_identifier_arn.PublisherIdentifierArn"
    """<p>The Amazon Resource Name (ARN) of the publisher to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeletePublisherRequest) -> dict:
    out: dict = {}
    return out
