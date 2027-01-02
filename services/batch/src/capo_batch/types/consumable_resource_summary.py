"""Generated from Smithy shape ``com.amazonaws.batch#ConsumableResourceSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.long
    import capo_batch.types.string


class ConsumableResourceSummary(TypedDict, closed=True):
    consumable_resource_arn: NotRequired["capo_batch.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the consumable resource.</p>"""
    consumable_resource_name: NotRequired["capo_batch.types.string.String"]
    """<p>The name of the consumable resource.</p>"""
    total_quantity: NotRequired["capo_batch.types.long.Long"]
    """<p>The total amount of the consumable resource that is available.</p>"""
    in_use_quantity: NotRequired["capo_batch.types.long.Long"]
    """<p>The amount of the consumable resource that is currently in use.</p>"""
    resource_type: NotRequired["capo_batch.types.string.String"]
    """<p>Indicates whether the resource is available to be re-used after a job completes. Can be one of: </p> <ul> <li> <p> <code>REPLENISHABLE</code> </p> </li> <li> <p> <code>NON_REPLENISHABLE</code> </p> </li> </ul>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConsumableResourceSummary:
    out: ConsumableResourceSummary = {}  # type: ignore[typeddict-item]
    if data.get("consumableResourceArn") is not None:
        out["consumable_resource_arn"] = data["consumableResourceArn"]
    if data.get("consumableResourceName") is not None:
        out["consumable_resource_name"] = data["consumableResourceName"]
    if data.get("totalQuantity") is not None:
        out["total_quantity"] = data["totalQuantity"]
    if data.get("inUseQuantity") is not None:
        out["in_use_quantity"] = data["inUseQuantity"]
    if data.get("resourceType") is not None:
        out["resource_type"] = data["resourceType"]
    return out
