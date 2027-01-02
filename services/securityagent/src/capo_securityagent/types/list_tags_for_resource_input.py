"""Generated from Smithy shape ``com.amazonaws.securityagent#ListTagsForResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.resource_arn


class ListTagsForResourceInput(TypedDict, closed=True):
    resource_arn: "capo_securityagent.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the resource to list tags for.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceInput) -> dict:
    out: dict = {}
    return out
