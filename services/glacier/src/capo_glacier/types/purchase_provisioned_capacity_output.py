"""Generated from Smithy shape ``com.amazonaws.glacier#PurchaseProvisionedCapacityOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glacier.types.string


class PurchaseProvisionedCapacityOutput(TypedDict, closed=True):
    capacity_id: NotRequired["capo_glacier.types.string.string"]
    """<p>The ID that identifies the provisioned capacity unit.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PurchaseProvisionedCapacityOutput:
    out: PurchaseProvisionedCapacityOutput = {}  # type: ignore[typeddict-item]
    return out
