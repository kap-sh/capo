"""Generated from Smithy shape ``com.amazonaws.mediaconvert#DtsxSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__integer_min48000_max48000
    import capo_mediaconvert.types.__integer_min160000_max448000
    import capo_mediaconvert.types.dtsx_coding_mode


class DtsxSettings(TypedDict, closed=True):
    bitrate: NotRequired[
        "capo_mediaconvert.types.__integer_min160000_max448000.__integerMin160000Max448000"
    ]
    """Specify the average bitrate for the DTS:X Profile 2 stream, in bits per second. Valid values depend on the coding mode: 160000, 192000, 224000, 256000, 288000 and 320000 for CODING_MODE_5_1, and 288000, 384000 and 448000 for CODING_MODE_5_1_4."""
    coding_mode: NotRequired["capo_mediaconvert.types.dtsx_coding_mode.DtsxCodingMode"]
    """DTS:X coding mode. Determines the number of input channels and the channel layout that the encoder emits. - CODING_MODE_5_1: 5.1 surround - CODING_MODE_5_1_4: 5.1.4 immersive"""
    sample_rate: NotRequired[
        "capo_mediaconvert.types.__integer_min48000_max48000.__integerMin48000Max48000"
    ]
    """This value must be 48000. It represents the sample rate in Hz."""


# --- restJson1 ser/de ---
def _serialize_json(value: DtsxSettings) -> dict:
    out: dict = {}
    if "bitrate" in value:
        out["bitrate"] = value["bitrate"]
    if "coding_mode" in value:
        import capo_mediaconvert.types.dtsx_coding_mode

        out["codingMode"] = capo_mediaconvert.types.dtsx_coding_mode._serialize_json(
            value["coding_mode"]
        )
    if "sample_rate" in value:
        out["sampleRate"] = value["sample_rate"]
    return out


def _deserialize_json(data: dict) -> DtsxSettings:
    out: DtsxSettings = {}  # type: ignore[typeddict-item]
    if data.get("bitrate") is not None:
        out["bitrate"] = data["bitrate"]
    if data.get("codingMode") is not None:
        import capo_mediaconvert.types.dtsx_coding_mode

        out["coding_mode"] = capo_mediaconvert.types.dtsx_coding_mode._deserialize_json(
            data["codingMode"]
        )
    if data.get("sampleRate") is not None:
        out["sample_rate"] = data["sampleRate"]
    return out
