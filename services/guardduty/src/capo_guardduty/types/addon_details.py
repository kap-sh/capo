"""Generated from Smithy shape ``com.amazonaws.guardduty#AddonDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string


class AddonDetails(TypedDict, closed=True):
    addon_version: NotRequired["capo_guardduty.types.string.String"]
    """<p>Version of the installed EKS add-on.</p>"""
    addon_status: NotRequired["capo_guardduty.types.string.String"]
    """<p>Status of the installed EKS add-on.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AddonDetails:
    out: AddonDetails = {}  # type: ignore[typeddict-item]
    if data.get("addonVersion") is not None:
        out["addon_version"] = data["addonVersion"]
    if data.get("addonStatus") is not None:
        out["addon_status"] = data["addonStatus"]
    return out
