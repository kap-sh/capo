"""Generated from Smithy shape ``com.amazonaws.guardduty#EbsSnapshot``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.non_empty_string


class EbsSnapshot(TypedDict, closed=True):
    device_name: NotRequired["capo_guardduty.types.non_empty_string.NonEmptyString"]
    """<p>The device name of the EBS snapshot that was scanned.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EbsSnapshot:
    out: EbsSnapshot = {}  # type: ignore[typeddict-item]
    if data.get("deviceName") is not None:
        out["device_name"] = data["deviceName"]
    return out
