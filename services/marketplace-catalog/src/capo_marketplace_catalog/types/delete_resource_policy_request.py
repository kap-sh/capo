"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#DeleteResourcePolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.resource_arn


class DeleteResourcePolicyRequest(TypedDict, closed=True):
    resource_arn: "capo_marketplace_catalog.types.resource_arn.ResourceARN"
    """<p>The Amazon Resource Name (ARN) of the entity resource that is associated with the resource policy.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteResourcePolicyRequest) -> dict:
    out: dict = {}
    return out
