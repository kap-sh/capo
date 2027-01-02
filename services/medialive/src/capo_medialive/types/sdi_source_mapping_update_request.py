"""Generated from Smithy shape ``com.amazonaws.medialive#SdiSourceMappingUpdateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__integer
    import capo_medialive.types.__string


class SdiSourceMappingUpdateRequest(TypedDict, closed=True):
    card_number: NotRequired["capo_medialive.types.__integer.__integer"]
    """A number that uniquely identifies the SDI card on the node hardware. For information about how physical cards are identified on your node hardware, see the documentation for your node hardware. The numbering always starts at 1."""
    channel_number: NotRequired["capo_medialive.types.__integer.__integer"]
    """A number that uniquely identifies a port on the card. This must be an SDI port (not a timecode port, for example). For information about how ports are identified on physical cards, see the documentation for your node hardware."""
    sdi_source: NotRequired["capo_medialive.types.__string.__string"]
    """The ID of a SDI source streaming on the given SDI capture card port."""


# --- restJson1 ser/de ---
def _serialize_json(value: SdiSourceMappingUpdateRequest) -> dict:
    out: dict = {}
    if "card_number" in value:
        out["cardNumber"] = value["card_number"]
    if "channel_number" in value:
        out["channelNumber"] = value["channel_number"]
    if "sdi_source" in value:
        out["sdiSource"] = value["sdi_source"]
    return out
