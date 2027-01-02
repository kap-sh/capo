"""Generated from Smithy shape ``com.amazonaws.mediaconvert#Vp8Settings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__double_min0
    import capo_mediaconvert.types.__integer_min0_max47185920
    import capo_mediaconvert.types.__integer_min1_max2147483647
    import capo_mediaconvert.types.__integer_min1000_max1152000000
    import capo_mediaconvert.types.vp8_framerate_control
    import capo_mediaconvert.types.vp8_framerate_conversion_algorithm
    import capo_mediaconvert.types.vp8_par_control
    import capo_mediaconvert.types.vp8_quality_tuning_level
    import capo_mediaconvert.types.vp8_rate_control_mode


class Vp8Settings(TypedDict, closed=True):
    bitrate: NotRequired[
        "capo_mediaconvert.types.__integer_min1000_max1152000000.__integerMin1000Max1152000000"
    ]
    """Target bitrate in bits/second. For example, enter five megabits per second as 5000000."""
    framerate_control: NotRequired[
        "capo_mediaconvert.types.vp8_framerate_control.Vp8FramerateControl"
    ]
    """If you are using the console, use the Framerate setting to specify the frame rate for this output. If you want to keep the same frame rate as the input video, choose Follow source. If you want to do frame rate conversion, choose a frame rate from the dropdown list or choose Custom. The framerates shown in the dropdown list are decimal approximations of fractions. If you choose Custom, specify your frame rate as a fraction."""
    framerate_conversion_algorithm: NotRequired[
        "capo_mediaconvert.types.vp8_framerate_conversion_algorithm.Vp8FramerateConversionAlgorithm"
    ]
    """Choose the method that you want MediaConvert to use when increasing or decreasing your video's frame rate. For numerically simple conversions, such as 60 fps to 30 fps: We recommend that you keep the default value, Drop duplicate. For numerically complex conversions, to avoid stutter: Choose Interpolate. This results in a smooth picture, but might introduce undesirable video artifacts. For complex frame rate conversions, especially if your source video has already been converted from its original cadence: Choose FrameFormer to do motion-compensated interpolation. FrameFormer uses the best conversion method frame by frame. Note that using FrameFormer increases the transcoding time and incurs a significant add-on cost. When you choose FrameFormer, your input video resolution must be at least 128x96. To create an output with the same number of frames as your input: Choose Maintain frame count. When you do, MediaConvert will not drop, interpolate, add, or otherwise change the frame count from your input to your output. Note that since the frame count is maintained, the duration of your output will become shorter at higher frame rates and longer at lower frame rates."""
    framerate_denominator: NotRequired[
        "capo_mediaconvert.types.__integer_min1_max2147483647.__integerMin1Max2147483647"
    ]
    """When you use the API for transcode jobs that use frame rate conversion, specify the frame rate as a fraction. For example, 24000 / 1001 = 23.976 fps. Use FramerateDenominator to specify the denominator of this fraction. In this example, use 1001 for the value of FramerateDenominator. When you use the console for transcode jobs that use frame rate conversion, provide the value as a decimal number for Framerate. In this example, specify 23.976."""
    framerate_numerator: NotRequired[
        "capo_mediaconvert.types.__integer_min1_max2147483647.__integerMin1Max2147483647"
    ]
    """When you use the API for transcode jobs that use frame rate conversion, specify the frame rate as a fraction. For example, 24000 / 1001 = 23.976 fps. Use FramerateNumerator to specify the numerator of this fraction. In this example, use 24000 for the value of FramerateNumerator. When you use the console for transcode jobs that use frame rate conversion, provide the value as a decimal number for Framerate. In this example, specify 23.976."""
    gop_size: NotRequired["capo_mediaconvert.types.__double_min0.__doubleMin0"]
    """GOP Length (keyframe interval) in frames. Must be greater than zero."""
    hrd_buffer_size: NotRequired[
        "capo_mediaconvert.types.__integer_min0_max47185920.__integerMin0Max47185920"
    ]
    """Optional. Size of buffer (HRD buffer model) in bits. For example, enter five megabits as 5000000."""
    max_bitrate: NotRequired[
        "capo_mediaconvert.types.__integer_min1000_max1152000000.__integerMin1000Max1152000000"
    ]
    """Ignore this setting unless you set qualityTuningLevel to MULTI_PASS. Optional. Specify the maximum bitrate in bits/second. For example, enter five megabits per second as 5000000. The default behavior uses twice the target bitrate as the maximum bitrate."""
    par_control: NotRequired["capo_mediaconvert.types.vp8_par_control.Vp8ParControl"]
    """Optional. Specify how the service determines the pixel aspect ratio (PAR) for this output. The default behavior, Follow source, uses the PAR from your input video for your output. To specify a different PAR in the console, choose any value other than Follow source. When you choose SPECIFIED for this setting, you must also specify values for the parNumerator and parDenominator settings."""
    par_denominator: NotRequired[
        "capo_mediaconvert.types.__integer_min1_max2147483647.__integerMin1Max2147483647"
    ]
    """Required when you set Pixel aspect ratio to SPECIFIED. On the console, this corresponds to any value other than Follow source. When you specify an output pixel aspect ratio (PAR) that is different from your input video PAR, provide your output PAR as a ratio. For example, for D1/DV NTSC widescreen, you would specify the ratio 40:33. In this example, the value for parDenominator is 33."""
    par_numerator: NotRequired[
        "capo_mediaconvert.types.__integer_min1_max2147483647.__integerMin1Max2147483647"
    ]
    """Required when you set Pixel aspect ratio to SPECIFIED. On the console, this corresponds to any value other than Follow source. When you specify an output pixel aspect ratio (PAR) that is different from your input video PAR, provide your output PAR as a ratio. For example, for D1/DV NTSC widescreen, you would specify the ratio 40:33. In this example, the value for parNumerator is 40."""
    quality_tuning_level: NotRequired[
        "capo_mediaconvert.types.vp8_quality_tuning_level.Vp8QualityTuningLevel"
    ]
    """Optional. Use Quality tuning level to choose how you want to trade off encoding speed for output video quality. The default behavior is faster, lower quality, multi-pass encoding."""
    rate_control_mode: NotRequired[
        "capo_mediaconvert.types.vp8_rate_control_mode.Vp8RateControlMode"
    ]
    """With the VP8 codec, you can use only the variable bitrate (VBR) rate control mode."""


# --- restJson1 ser/de ---
def _serialize_json(value: Vp8Settings) -> dict:
    out: dict = {}
    if "bitrate" in value:
        out["bitrate"] = value["bitrate"]
    if "framerate_control" in value:
        import capo_mediaconvert.types.vp8_framerate_control

        out["framerateControl"] = (
            capo_mediaconvert.types.vp8_framerate_control._serialize_json(
                value["framerate_control"]
            )
        )
    if "framerate_conversion_algorithm" in value:
        import capo_mediaconvert.types.vp8_framerate_conversion_algorithm

        out["framerateConversionAlgorithm"] = (
            capo_mediaconvert.types.vp8_framerate_conversion_algorithm._serialize_json(
                value["framerate_conversion_algorithm"]
            )
        )
    if "framerate_denominator" in value:
        out["framerateDenominator"] = value["framerate_denominator"]
    if "framerate_numerator" in value:
        out["framerateNumerator"] = value["framerate_numerator"]
    if "gop_size" in value:
        out["gopSize"] = (
            "NaN"
            if value["gop_size"] != value["gop_size"]
            else "Infinity"
            if value["gop_size"] == float("inf")
            else "-Infinity"
            if value["gop_size"] == float("-inf")
            else value["gop_size"]
        )
    if "hrd_buffer_size" in value:
        out["hrdBufferSize"] = value["hrd_buffer_size"]
    if "max_bitrate" in value:
        out["maxBitrate"] = value["max_bitrate"]
    if "par_control" in value:
        import capo_mediaconvert.types.vp8_par_control

        out["parControl"] = capo_mediaconvert.types.vp8_par_control._serialize_json(
            value["par_control"]
        )
    if "par_denominator" in value:
        out["parDenominator"] = value["par_denominator"]
    if "par_numerator" in value:
        out["parNumerator"] = value["par_numerator"]
    if "quality_tuning_level" in value:
        import capo_mediaconvert.types.vp8_quality_tuning_level

        out["qualityTuningLevel"] = (
            capo_mediaconvert.types.vp8_quality_tuning_level._serialize_json(
                value["quality_tuning_level"]
            )
        )
    if "rate_control_mode" in value:
        import capo_mediaconvert.types.vp8_rate_control_mode

        out["rateControlMode"] = (
            capo_mediaconvert.types.vp8_rate_control_mode._serialize_json(
                value["rate_control_mode"]
            )
        )
    return out


def _deserialize_json(data: dict) -> Vp8Settings:
    out: Vp8Settings = {}  # type: ignore[typeddict-item]
    if data.get("bitrate") is not None:
        out["bitrate"] = data["bitrate"]
    if data.get("framerateControl") is not None:
        import capo_mediaconvert.types.vp8_framerate_control

        out["framerate_control"] = (
            capo_mediaconvert.types.vp8_framerate_control._deserialize_json(
                data["framerateControl"]
            )
        )
    if data.get("framerateConversionAlgorithm") is not None:
        import capo_mediaconvert.types.vp8_framerate_conversion_algorithm

        out["framerate_conversion_algorithm"] = (
            capo_mediaconvert.types.vp8_framerate_conversion_algorithm._deserialize_json(
                data["framerateConversionAlgorithm"]
            )
        )
    if data.get("framerateDenominator") is not None:
        out["framerate_denominator"] = data["framerateDenominator"]
    if data.get("framerateNumerator") is not None:
        out["framerate_numerator"] = data["framerateNumerator"]
    if data.get("gopSize") is not None:
        out["gop_size"] = float(data["gopSize"])
    if data.get("hrdBufferSize") is not None:
        out["hrd_buffer_size"] = data["hrdBufferSize"]
    if data.get("maxBitrate") is not None:
        out["max_bitrate"] = data["maxBitrate"]
    if data.get("parControl") is not None:
        import capo_mediaconvert.types.vp8_par_control

        out["par_control"] = capo_mediaconvert.types.vp8_par_control._deserialize_json(
            data["parControl"]
        )
    if data.get("parDenominator") is not None:
        out["par_denominator"] = data["parDenominator"]
    if data.get("parNumerator") is not None:
        out["par_numerator"] = data["parNumerator"]
    if data.get("qualityTuningLevel") is not None:
        import capo_mediaconvert.types.vp8_quality_tuning_level

        out["quality_tuning_level"] = (
            capo_mediaconvert.types.vp8_quality_tuning_level._deserialize_json(
                data["qualityTuningLevel"]
            )
        )
    if data.get("rateControlMode") is not None:
        import capo_mediaconvert.types.vp8_rate_control_mode

        out["rate_control_mode"] = (
            capo_mediaconvert.types.vp8_rate_control_mode._deserialize_json(
                data["rateControlMode"]
            )
        )
    return out
