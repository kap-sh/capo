"""Generated from Smithy shape ``com.amazonaws.mediapackage#RotateChannelCredentialsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediapackage.types.__string


class RotateChannelCredentialsRequest(TypedDict, closed=True):
    id: "capo_mediapackage.types.__string.__string"
    """The ID of the channel to update."""


# --- restJson1 ser/de ---
def _serialize_json(value: RotateChannelCredentialsRequest) -> dict:
    out: dict = {}
    return out
