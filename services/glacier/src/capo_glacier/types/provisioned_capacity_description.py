"""Generated from Smithy shape ``com.amazonaws.glacier#ProvisionedCapacityDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glacier.types.string


class ProvisionedCapacityDescription(TypedDict, closed=True):
    capacity_id: NotRequired["capo_glacier.types.string.string"]
    """<p>The ID that identifies the provisioned capacity unit.</p>"""
    start_date: NotRequired["capo_glacier.types.string.string"]
    """<p>The date that the provisioned capacity unit was purchased, in Universal Coordinated Time (UTC).</p>"""
    expiration_date: NotRequired["capo_glacier.types.string.string"]
    """<p>The date that the provisioned capacity unit expires, in Universal Coordinated Time (UTC).</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProvisionedCapacityDescription:
    out: ProvisionedCapacityDescription = {}  # type: ignore[typeddict-item]
    if data.get("CapacityId") is not None:
        out["capacity_id"] = data["CapacityId"]
    if data.get("StartDate") is not None:
        out["start_date"] = data["StartDate"]
    if data.get("ExpirationDate") is not None:
        out["expiration_date"] = data["ExpirationDate"]
    return out
