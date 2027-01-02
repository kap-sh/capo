"""Generated from Smithy shape ``com.amazonaws.connect#GlobalResiliencyMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.active_region
    import capo_connect.types.origin_region
    import capo_connect.types.traffic_distribution_group_id


class GlobalResiliencyMetadata(TypedDict, closed=True):
    active_region: NotRequired["capo_connect.types.active_region.ActiveRegion"]
    """<p>The current AWS region in which the contact is active. This indicates where the contact is being processed in real-time.</p>"""
    origin_region: NotRequired["capo_connect.types.origin_region.OriginRegion"]
    """<p>The AWS region where the contact was originally created and initiated. This may differ from the ActiveRegion if the contact has been transferred across regions.</p>"""
    traffic_distribution_group_id: NotRequired[
        "capo_connect.types.traffic_distribution_group_id.TrafficDistributionGroupId"
    ]
    """<p>The identifier of the traffic distribution group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GlobalResiliencyMetadata:
    out: GlobalResiliencyMetadata = {}  # type: ignore[typeddict-item]
    if data.get("ActiveRegion") is not None:
        out["active_region"] = data["ActiveRegion"]
    if data.get("OriginRegion") is not None:
        out["origin_region"] = data["OriginRegion"]
    if data.get("TrafficDistributionGroupId") is not None:
        out["traffic_distribution_group_id"] = data["TrafficDistributionGroupId"]
    return out
