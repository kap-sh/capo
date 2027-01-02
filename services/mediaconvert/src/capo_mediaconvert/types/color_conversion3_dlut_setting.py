"""Generated from Smithy shape ``com.amazonaws.mediaconvert#ColorConversion3DLUTSetting``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__integer_min0_max2147483647
    import capo_mediaconvert.types.__string_min14_pattern_s3_cube_cube_https_cube_cube
    import capo_mediaconvert.types.color_space


class ColorConversion3DLUTSetting(TypedDict, closed=True):
    file_input: NotRequired[
        "capo_mediaconvert.types.__string_min14_pattern_s3_cube_cube_https_cube_cube.__stringMin14PatternS3CubeCUBEHttpsCubeCUBE"
    ]
    """Specify the input file S3, HTTP, or HTTPS URL for your 3D LUT .cube file. Note that MediaConvert accepts 3D LUT files up to 8MB in size."""
    input_color_space: NotRequired["capo_mediaconvert.types.color_space.ColorSpace"]
    """Specify which inputs use this 3D LUT, according to their color space."""
    input_mastering_luminance: NotRequired[
        "capo_mediaconvert.types.__integer_min0_max2147483647.__integerMin0Max2147483647"
    ]
    """Specify which inputs use this 3D LUT, according to their luminance. To apply this 3D LUT to HDR10 or P3D65 (HDR) inputs with a specific mastering luminance: Enter an integer from 0 to 2147483647, corresponding to the input's Maximum luminance value. To apply this 3D LUT to any input regardless of its luminance: Leave blank, or enter 0."""
    output_color_space: NotRequired["capo_mediaconvert.types.color_space.ColorSpace"]
    """Specify which outputs use this 3D LUT, according to their color space."""
    output_mastering_luminance: NotRequired[
        "capo_mediaconvert.types.__integer_min0_max2147483647.__integerMin0Max2147483647"
    ]
    """Specify which outputs use this 3D LUT, according to their luminance. To apply this 3D LUT to HDR10 or P3D65 (HDR) outputs with a specific luminance: Enter an integer from 0 to 2147483647, corresponding to the output's luminance. To apply this 3D LUT to any output regardless of its luminance: Leave blank, or enter 0."""


# --- restJson1 ser/de ---
def _serialize_json(value: ColorConversion3DLUTSetting) -> dict:
    out: dict = {}
    if "file_input" in value:
        out["fileInput"] = value["file_input"]
    if "input_color_space" in value:
        import capo_mediaconvert.types.color_space

        out["inputColorSpace"] = capo_mediaconvert.types.color_space._serialize_json(
            value["input_color_space"]
        )
    if "input_mastering_luminance" in value:
        out["inputMasteringLuminance"] = value["input_mastering_luminance"]
    if "output_color_space" in value:
        import capo_mediaconvert.types.color_space

        out["outputColorSpace"] = capo_mediaconvert.types.color_space._serialize_json(
            value["output_color_space"]
        )
    if "output_mastering_luminance" in value:
        out["outputMasteringLuminance"] = value["output_mastering_luminance"]
    return out


def _deserialize_json(data: dict) -> ColorConversion3DLUTSetting:
    out: ColorConversion3DLUTSetting = {}  # type: ignore[typeddict-item]
    if data.get("fileInput") is not None:
        out["file_input"] = data["fileInput"]
    if data.get("inputColorSpace") is not None:
        import capo_mediaconvert.types.color_space

        out["input_color_space"] = (
            capo_mediaconvert.types.color_space._deserialize_json(
                data["inputColorSpace"]
            )
        )
    if data.get("inputMasteringLuminance") is not None:
        out["input_mastering_luminance"] = data["inputMasteringLuminance"]
    if data.get("outputColorSpace") is not None:
        import capo_mediaconvert.types.color_space

        out["output_color_space"] = (
            capo_mediaconvert.types.color_space._deserialize_json(
                data["outputColorSpace"]
            )
        )
    if data.get("outputMasteringLuminance") is not None:
        out["output_mastering_luminance"] = data["outputMasteringLuminance"]
    return out
