"""Generated from Smithy shape ``com.amazonaws.greengrassv2#UpdateConnectivityInfoResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrassv2.types.string


class UpdateConnectivityInfoResponse(TypedDict, closed=True):
    version: NotRequired["capo_greengrassv2.types.string.String"]
    """<p>The new version of the connectivity information for the core device.</p>"""
    message: NotRequired["capo_greengrassv2.types.string.String"]
    """<p>A message about the connectivity information update request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateConnectivityInfoResponse:
    out: UpdateConnectivityInfoResponse = {}  # type: ignore[typeddict-item]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
