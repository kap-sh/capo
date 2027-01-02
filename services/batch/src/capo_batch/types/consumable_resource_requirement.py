"""Generated from Smithy shape ``com.amazonaws.batch#ConsumableResourceRequirement``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.long
    import capo_batch.types.string


class ConsumableResourceRequirement(TypedDict, closed=True):
    consumable_resource: NotRequired["capo_batch.types.string.String"]
    """<p>The name or ARN of the consumable resource.</p>"""
    quantity: NotRequired["capo_batch.types.long.Long"]
    """<p>The quantity of the consumable resource that is needed.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ConsumableResourceRequirement) -> dict:
    out: dict = {}
    if "consumable_resource" in value:
        out["consumableResource"] = value["consumable_resource"]
    if "quantity" in value:
        out["quantity"] = value["quantity"]
    return out


def _deserialize_json(data: dict) -> ConsumableResourceRequirement:
    out: ConsumableResourceRequirement = {}  # type: ignore[typeddict-item]
    if data.get("consumableResource") is not None:
        out["consumable_resource"] = data["consumableResource"]
    if data.get("quantity") is not None:
        out["quantity"] = data["quantity"]
    return out
