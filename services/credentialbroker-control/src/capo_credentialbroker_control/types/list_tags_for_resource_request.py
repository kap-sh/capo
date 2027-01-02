"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.resource_arn


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_credentialbroker_control.types.resource_arn.ResourceArn"
    """<p>Amazon Resource Name of a taggable resource, either a credential provider pool or a credential provider within a pool.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    return out
