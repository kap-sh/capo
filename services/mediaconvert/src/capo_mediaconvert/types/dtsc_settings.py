"""Generated from Smithy shape ``com.amazonaws.mediaconvert#DtscSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__integer_min48000_max48000
    import capo_mediaconvert.types.__integer_min768000_max768000


class DtscSettings(TypedDict, closed=True):
    bitrate: NotRequired[
        "capo_mediaconvert.types.__integer_min768000_max768000.__integerMin768000Max768000"
    ]
    """Specify the bitrate for the DTS Digital Surround stream, in bits per second. The only valid value is 768000."""
    sample_rate: NotRequired[
        "capo_mediaconvert.types.__integer_min48000_max48000.__integerMin48000Max48000"
    ]
    """This value must be 48000. It represents the sample rate in Hz."""


# --- restJson1 ser/de ---
def _serialize_json(value: DtscSettings) -> dict:
    out: dict = {}
    if "bitrate" in value:
        out["bitrate"] = value["bitrate"]
    if "sample_rate" in value:
        out["sampleRate"] = value["sample_rate"]
    return out


def _deserialize_json(data: dict) -> DtscSettings:
    out: DtscSettings = {}  # type: ignore[typeddict-item]
    if data.get("bitrate") is not None:
        out["bitrate"] = data["bitrate"]
    if data.get("sampleRate") is not None:
        out["sample_rate"] = data["sampleRate"]
    return out
