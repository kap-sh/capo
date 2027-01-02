"""Generated from Smithy shape ``com.amazonaws.mgn#ExportErrorData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.large_bounded_string


class ExportErrorData(TypedDict, closed=True):
    raw_error: NotRequired["capo_mgn.types.large_bounded_string.LargeBoundedString"]
    """<p>Export errors data raw error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExportErrorData:
    out: ExportErrorData = {}  # type: ignore[typeddict-item]
    if data.get("rawError") is not None:
        out["raw_error"] = data["rawError"]
    return out
