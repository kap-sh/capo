"""Generated from Smithy shape ``com.amazonaws.medialive#ColorCorrection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string
    import capo_medialive.types.color_space


class ColorCorrection(TypedDict, closed=True):
    input_color_space: NotRequired["capo_medialive.types.color_space.ColorSpace"]
    """The color space of the input."""
    output_color_space: NotRequired["capo_medialive.types.color_space.ColorSpace"]
    """The color space of the output."""
    uri: NotRequired["capo_medialive.types.__string.__string"]
    """The URI of the 3D LUT file. The protocol must be 's3:' or 's3ssl:':."""


# --- restJson1 ser/de ---
def _serialize_json(value: ColorCorrection) -> dict:
    out: dict = {}
    if "input_color_space" in value:
        import capo_medialive.types.color_space

        out["inputColorSpace"] = capo_medialive.types.color_space._serialize_json(
            value["input_color_space"]
        )
    if "output_color_space" in value:
        import capo_medialive.types.color_space

        out["outputColorSpace"] = capo_medialive.types.color_space._serialize_json(
            value["output_color_space"]
        )
    if "uri" in value:
        out["uri"] = value["uri"]
    return out


def _deserialize_json(data: dict) -> ColorCorrection:
    out: ColorCorrection = {}  # type: ignore[typeddict-item]
    if data.get("inputColorSpace") is not None:
        import capo_medialive.types.color_space

        out["input_color_space"] = capo_medialive.types.color_space._deserialize_json(
            data["inputColorSpace"]
        )
    if data.get("outputColorSpace") is not None:
        import capo_medialive.types.color_space

        out["output_color_space"] = capo_medialive.types.color_space._deserialize_json(
            data["outputColorSpace"]
        )
    if data.get("uri") is not None:
        out["uri"] = data["uri"]
    return out
