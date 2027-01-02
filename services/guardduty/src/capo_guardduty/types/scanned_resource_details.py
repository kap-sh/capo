"""Generated from Smithy shape ``com.amazonaws.guardduty#ScannedResourceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.ebs_snapshot
    import capo_guardduty.types.volume_detail


class ScannedResourceDetails(TypedDict, closed=True):
    ebs_volume: NotRequired["capo_guardduty.types.volume_detail.VolumeDetail"]
    """<p>Contains information about the EBS volume that was scanned.</p>"""
    ebs_snapshot: NotRequired["capo_guardduty.types.ebs_snapshot.EbsSnapshot"]
    """<p>Contains information about the EBS snapshot that was scanned.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ScannedResourceDetails:
    out: ScannedResourceDetails = {}  # type: ignore[typeddict-item]
    if data.get("ebsVolume") is not None:
        import capo_guardduty.types.volume_detail

        out["ebs_volume"] = capo_guardduty.types.volume_detail._deserialize_json(
            data["ebsVolume"]
        )
    if data.get("ebsSnapshot") is not None:
        import capo_guardduty.types.ebs_snapshot

        out["ebs_snapshot"] = capo_guardduty.types.ebs_snapshot._deserialize_json(
            data["ebsSnapshot"]
        )
    return out
