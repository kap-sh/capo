"""Generated from Smithy shape ``com.amazonaws.guardduty#Volume``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.host_path
    import capo_guardduty.types.string


class Volume(TypedDict, closed=True):
    name: NotRequired["capo_guardduty.types.string.String"]
    """<p>Volume name.</p>"""
    host_path: NotRequired["capo_guardduty.types.host_path.HostPath"]
    """<p>Represents a pre-existing file or directory on the host machine that the volume maps to.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Volume:
    out: Volume = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("hostPath") is not None:
        import capo_guardduty.types.host_path

        out["host_path"] = capo_guardduty.types.host_path._deserialize_json(
            data["hostPath"]
        )
    return out
