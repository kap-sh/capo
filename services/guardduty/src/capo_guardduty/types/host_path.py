"""Generated from Smithy shape ``com.amazonaws.guardduty#HostPath``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string


class HostPath(TypedDict, closed=True):
    path: NotRequired["capo_guardduty.types.string.String"]
    """<p>Path of the file or directory on the host that the volume maps to.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> HostPath:
    out: HostPath = {}  # type: ignore[typeddict-item]
    if data.get("path") is not None:
        out["path"] = data["path"]
    return out
