"""Generated from Smithy shape ``com.amazonaws.medialive#SdiSourceMapping``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__integer
    import capo_medialive.types.__string


class SdiSourceMapping(TypedDict, closed=True):
    card_number: NotRequired["capo_medialive.types.__integer.__integer"]
    """A number that uniquely identifies the SDI card on the node hardware."""
    channel_number: NotRequired["capo_medialive.types.__integer.__integer"]
    """A number that uniquely identifies a port on the SDI card."""
    sdi_source: NotRequired["capo_medialive.types.__string.__string"]
    """The ID of the SdiSource to associate with this port on this card. You can use the ListSdiSources operation to discover all the IDs."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SdiSourceMapping:
    out: SdiSourceMapping = {}  # type: ignore[typeddict-item]
    if data.get("cardNumber") is not None:
        out["card_number"] = data["cardNumber"]
    if data.get("channelNumber") is not None:
        out["channel_number"] = data["channelNumber"]
    if data.get("sdiSource") is not None:
        out["sdi_source"] = data["sdiSource"]
    return out
