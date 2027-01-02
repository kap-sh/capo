"""Generated from Smithy shape ``com.amazonaws.batch#CreateConsumableResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.string


class CreateConsumableResourceResponse(TypedDict, closed=True):
    consumable_resource_name: NotRequired["capo_batch.types.string.String"]
    """<p>The name of the consumable resource.</p>"""
    consumable_resource_arn: NotRequired["capo_batch.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the consumable resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateConsumableResourceResponse:
    out: CreateConsumableResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("consumableResourceName") is not None:
        out["consumable_resource_name"] = data["consumableResourceName"]
    if data.get("consumableResourceArn") is not None:
        out["consumable_resource_arn"] = data["consumableResourceArn"]
    return out
