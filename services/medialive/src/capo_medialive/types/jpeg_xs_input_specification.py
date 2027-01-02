"""Generated from Smithy shape ``com.amazonaws.medialive#JpegXsInputSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.input_codec
    import capo_medialive.types.jpeg_xs_input_maximum_bitrate
    import capo_medialive.types.jpeg_xs_input_resolution


class JpegXsInputSpecification(TypedDict, closed=True):
    codec: NotRequired["capo_medialive.types.input_codec.InputCodec"]
    """The input codec. The only valid value is JPEGXS."""
    maximum_bitrate: NotRequired[
        "capo_medialive.types.jpeg_xs_input_maximum_bitrate.JpegXsInputMaximumBitrate"
    ]
    """The maximum input bitrate. The only valid value is MAX_500_MBPS."""
    resolution: NotRequired[
        "capo_medialive.types.jpeg_xs_input_resolution.JpegXsInputResolution"
    ]
    """The maximum input resolution. The only valid value is HD."""


# --- restJson1 ser/de ---
def _serialize_json(value: JpegXsInputSpecification) -> dict:
    out: dict = {}
    if "codec" in value:
        import capo_medialive.types.input_codec

        out["codec"] = capo_medialive.types.input_codec._serialize_json(value["codec"])
    if "maximum_bitrate" in value:
        import capo_medialive.types.jpeg_xs_input_maximum_bitrate

        out["maximumBitrate"] = (
            capo_medialive.types.jpeg_xs_input_maximum_bitrate._serialize_json(
                value["maximum_bitrate"]
            )
        )
    if "resolution" in value:
        import capo_medialive.types.jpeg_xs_input_resolution

        out["resolution"] = (
            capo_medialive.types.jpeg_xs_input_resolution._serialize_json(
                value["resolution"]
            )
        )
    return out


def _deserialize_json(data: dict) -> JpegXsInputSpecification:
    out: JpegXsInputSpecification = {}  # type: ignore[typeddict-item]
    if data.get("codec") is not None:
        import capo_medialive.types.input_codec

        out["codec"] = capo_medialive.types.input_codec._deserialize_json(data["codec"])
    if data.get("maximumBitrate") is not None:
        import capo_medialive.types.jpeg_xs_input_maximum_bitrate

        out["maximum_bitrate"] = (
            capo_medialive.types.jpeg_xs_input_maximum_bitrate._deserialize_json(
                data["maximumBitrate"]
            )
        )
    if data.get("resolution") is not None:
        import capo_medialive.types.jpeg_xs_input_resolution

        out["resolution"] = (
            capo_medialive.types.jpeg_xs_input_resolution._deserialize_json(
                data["resolution"]
            )
        )
    return out
