"""Generated from Smithy shape ``com.amazonaws.greengrass#UpdateConnectivityInfoResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class UpdateConnectivityInfoResponse(TypedDict, closed=True):
    message: NotRequired["capo_greengrass.types.__string.__string"]
    """A message about the connectivity info update request."""
    version: NotRequired["capo_greengrass.types.__string.__string"]
    """The new version of the connectivity info."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateConnectivityInfoResponse:
    out: UpdateConnectivityInfoResponse = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    return out
