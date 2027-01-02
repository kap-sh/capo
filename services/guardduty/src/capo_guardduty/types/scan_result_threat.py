"""Generated from Smithy shape ``com.amazonaws.guardduty#ScanResultThreat``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.detection_source
    import capo_guardduty.types.item_details_list
    import capo_guardduty.types.non_empty_string
    import capo_guardduty.types.positive_long


class ScanResultThreat(TypedDict, closed=True):
    name: NotRequired["capo_guardduty.types.non_empty_string.NonEmptyString"]
    """<p>The name of the detected threat.</p>"""
    source: NotRequired["capo_guardduty.types.detection_source.DetectionSource"]
    """<p>The source that detected this threat.</p>"""
    count: NotRequired["capo_guardduty.types.positive_long.PositiveLong"]
    """<p>The number of instances of this threat that were detected.</p>"""
    hash: NotRequired["capo_guardduty.types.non_empty_string.NonEmptyString"]
    """<p>The hash value associated with the detected threat.</p>"""
    item_details: NotRequired["capo_guardduty.types.item_details_list.ItemDetailsList"]
    """<p>Additional information about where this threat was detected.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ScanResultThreat:
    out: ScanResultThreat = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("source") is not None:
        import capo_guardduty.types.detection_source

        out["source"] = capo_guardduty.types.detection_source._deserialize_json(
            data["source"]
        )
    if data.get("count") is not None:
        out["count"] = data["count"]
    if data.get("hash") is not None:
        out["hash"] = data["hash"]
    if data.get("itemDetails") is not None:
        import capo_guardduty.types.item_details_list

        out["item_details"] = capo_guardduty.types.item_details_list._deserialize_json(
            data["itemDetails"]
        )
    return out
