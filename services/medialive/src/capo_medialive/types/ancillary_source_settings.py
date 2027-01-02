"""Generated from Smithy shape ``com.amazonaws.medialive#AncillarySourceSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__integer_min1_max4


class AncillarySourceSettings(TypedDict, closed=True):
    source_ancillary_channel_number: NotRequired[
        "capo_medialive.types.__integer_min1_max4.__integerMin1Max4"
    ]
    """Specifies the number (1 to 4) of the captions channel you want to extract from the ancillary captions. If you plan to convert the ancillary captions to another format, complete this field. If you plan to choose Embedded as the captions destination in the output (to pass through all the channels in the ancillary captions), leave this field blank because MediaLive ignores the field."""


# --- restJson1 ser/de ---
def _serialize_json(value: AncillarySourceSettings) -> dict:
    out: dict = {}
    if "source_ancillary_channel_number" in value:
        out["sourceAncillaryChannelNumber"] = value["source_ancillary_channel_number"]
    return out


def _deserialize_json(data: dict) -> AncillarySourceSettings:
    out: AncillarySourceSettings = {}  # type: ignore[typeddict-item]
    if data.get("sourceAncillaryChannelNumber") is not None:
        out["source_ancillary_channel_number"] = data["sourceAncillaryChannelNumber"]
    return out
