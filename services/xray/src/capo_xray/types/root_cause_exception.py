"""Generated from Smithy shape ``com.amazonaws.xray#RootCauseException``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.string


class RootCauseException(TypedDict, closed=True):
    name: NotRequired["capo_xray.types.string.String"]
    """<p>The name of the exception.</p>"""
    message: NotRequired["capo_xray.types.string.String"]
    """<p>The message of the exception.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RootCauseException:
    out: RootCauseException = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
