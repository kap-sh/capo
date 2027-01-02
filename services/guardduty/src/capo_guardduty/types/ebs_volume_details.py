"""Generated from Smithy shape ``com.amazonaws.guardduty#EbsVolumeDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.volume_details


class EbsVolumeDetails(TypedDict, closed=True):
    scanned_volume_details: NotRequired[
        "capo_guardduty.types.volume_details.VolumeDetails"
    ]
    """<p>List of EBS volumes that were scanned.</p>"""
    skipped_volume_details: NotRequired[
        "capo_guardduty.types.volume_details.VolumeDetails"
    ]
    """<p>List of EBS volumes that were skipped from the malware scan.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EbsVolumeDetails:
    out: EbsVolumeDetails = {}  # type: ignore[typeddict-item]
    if data.get("scannedVolumeDetails") is not None:
        import capo_guardduty.types.volume_details

        out["scanned_volume_details"] = (
            capo_guardduty.types.volume_details._deserialize_json(
                data["scannedVolumeDetails"]
            )
        )
    if data.get("skippedVolumeDetails") is not None:
        import capo_guardduty.types.volume_details

        out["skipped_volume_details"] = (
            capo_guardduty.types.volume_details._deserialize_json(
                data["skippedVolumeDetails"]
            )
        )
    return out
