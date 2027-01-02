"""Generated from Smithy shape ``com.amazonaws.mediaconvert#AncillarySourceSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__integer_min1_max4
    import capo_mediaconvert.types.ancillary_convert608_to708
    import capo_mediaconvert.types.ancillary_terminate_captions


class AncillarySourceSettings(TypedDict, closed=True):
    convert608_to708: NotRequired[
        "capo_mediaconvert.types.ancillary_convert608_to708.AncillaryConvert608To708"
    ]
    """Specify whether this set of input captions appears in your outputs in both 608 and 708 format. If you choose Upconvert, MediaConvert includes the captions data in two ways: it passes the 608 data through using the 608 compatibility bytes fields of the 708 wrapper, and it also translates the 608 data into 708."""
    source_ancillary_channel_number: NotRequired[
        "capo_mediaconvert.types.__integer_min1_max4.__integerMin1Max4"
    ]
    """Specifies the 608 channel number in the ancillary data track from which to extract captions. Unused for passthrough."""
    terminate_captions: NotRequired[
        "capo_mediaconvert.types.ancillary_terminate_captions.AncillaryTerminateCaptions"
    ]
    """By default, the service terminates any unterminated captions at the end of each input. If you want the caption to continue onto your next input, disable this setting."""


# --- restJson1 ser/de ---
def _serialize_json(value: AncillarySourceSettings) -> dict:
    out: dict = {}
    if "convert608_to708" in value:
        import capo_mediaconvert.types.ancillary_convert608_to708

        out["convert608To708"] = (
            capo_mediaconvert.types.ancillary_convert608_to708._serialize_json(
                value["convert608_to708"]
            )
        )
    if "source_ancillary_channel_number" in value:
        out["sourceAncillaryChannelNumber"] = value["source_ancillary_channel_number"]
    if "terminate_captions" in value:
        import capo_mediaconvert.types.ancillary_terminate_captions

        out["terminateCaptions"] = (
            capo_mediaconvert.types.ancillary_terminate_captions._serialize_json(
                value["terminate_captions"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AncillarySourceSettings:
    out: AncillarySourceSettings = {}  # type: ignore[typeddict-item]
    if data.get("convert608To708") is not None:
        import capo_mediaconvert.types.ancillary_convert608_to708

        out["convert608_to708"] = (
            capo_mediaconvert.types.ancillary_convert608_to708._deserialize_json(
                data["convert608To708"]
            )
        )
    if data.get("sourceAncillaryChannelNumber") is not None:
        out["source_ancillary_channel_number"] = data["sourceAncillaryChannelNumber"]
    if data.get("terminateCaptions") is not None:
        import capo_mediaconvert.types.ancillary_terminate_captions

        out["terminate_captions"] = (
            capo_mediaconvert.types.ancillary_terminate_captions._deserialize_json(
                data["terminateCaptions"]
            )
        )
    return out
