"""Generated from Smithy shape ``com.amazonaws.batch#UpdateConsumableResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.long
    import capo_batch.types.string


class UpdateConsumableResourceResponse(TypedDict, closed=True):
    consumable_resource_name: NotRequired["capo_batch.types.string.String"]
    """<p>The name of the consumable resource to be updated.</p>"""
    consumable_resource_arn: NotRequired["capo_batch.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the consumable resource.</p>"""
    total_quantity: NotRequired["capo_batch.types.long.Long"]
    """<p>The total amount of the consumable resource that is available.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateConsumableResourceResponse:
    out: UpdateConsumableResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("consumableResourceName") is not None:
        out["consumable_resource_name"] = data["consumableResourceName"]
    if data.get("consumableResourceArn") is not None:
        out["consumable_resource_arn"] = data["consumableResourceArn"]
    if data.get("totalQuantity") is not None:
        out["total_quantity"] = data["totalQuantity"]
    return out
