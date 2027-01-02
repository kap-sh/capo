"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.resource_arn


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_agent_registry_control.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the resource to list tags for. Supported resources include registries and registry records.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    return out
