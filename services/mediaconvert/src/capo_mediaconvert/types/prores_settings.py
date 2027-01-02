"""Generated from Smithy shape ``com.amazonaws.mediaconvert#ProresSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__integer_min1_max2147483647
    import capo_mediaconvert.types.__list_of_frame_metric_type
    import capo_mediaconvert.types.prores_chroma_sampling
    import capo_mediaconvert.types.prores_codec_profile
    import capo_mediaconvert.types.prores_framerate_control
    import capo_mediaconvert.types.prores_framerate_conversion_algorithm
    import capo_mediaconvert.types.prores_interlace_mode
    import capo_mediaconvert.types.prores_par_control
    import capo_mediaconvert.types.prores_scan_type_conversion_mode
    import capo_mediaconvert.types.prores_slow_pal
    import capo_mediaconvert.types.prores_telecine


class ProresSettings(TypedDict, closed=True):
    chroma_sampling: NotRequired[
        "capo_mediaconvert.types.prores_chroma_sampling.ProresChromaSampling"
    ]
    """This setting applies only to ProRes 4444 and ProRes 4444 XQ outputs that you create from inputs that use 4:4:4 chroma sampling. Set Preserve 4:4:4 sampling to allow outputs to also use 4:4:4 chroma sampling. You must specify a value for this setting when your output codec profile supports 4:4:4 chroma sampling. Related Settings: For Apple ProRes outputs with 4:4:4 chroma sampling: Choose Preserve 4:4:4 sampling. Use when your input has 4:4:4 chroma sampling and your output codec Profile is Apple ProRes 4444 or 4444 XQ. Note that when you choose Preserve 4:4:4 sampling, you cannot include any of the following Preprocessors: Dolby Vision, HDR10+, or Noise reducer."""
    codec_profile: NotRequired[
        "capo_mediaconvert.types.prores_codec_profile.ProresCodecProfile"
    ]
    """Use Profile to specify the type of Apple ProRes codec to use for this output."""
    framerate_control: NotRequired[
        "capo_mediaconvert.types.prores_framerate_control.ProresFramerateControl"
    ]
    """If you are using the console, use the Framerate setting to specify the frame rate for this output. If you want to keep the same frame rate as the input video, choose Follow source. If you want to do frame rate conversion, choose a frame rate from the dropdown list or choose Custom. The framerates shown in the dropdown list are decimal approximations of fractions. If you choose Custom, specify your frame rate as a fraction."""
    framerate_conversion_algorithm: NotRequired[
        "capo_mediaconvert.types.prores_framerate_conversion_algorithm.ProresFramerateConversionAlgorithm"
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
    interlace_mode: NotRequired[
        "capo_mediaconvert.types.prores_interlace_mode.ProresInterlaceMode"
    ]
    """Choose the scan line type for the output. Keep the default value, Progressive to create a progressive output, regardless of the scan type of your input. Use Top field first or Bottom field first to create an output that's interlaced with the same field polarity throughout. Use Follow, default top or Follow, default bottom to produce outputs with the same field polarity as the source. For jobs that have multiple inputs, the output field polarity might change over the course of the output. Follow behavior depends on the input scan type. If the source is interlaced, the output will be interlaced with the same polarity as the source. If the source is progressive, the output will be interlaced with top field bottom field first, depending on which of the Follow options you choose."""
    par_control: NotRequired[
        "capo_mediaconvert.types.prores_par_control.ProresParControl"
    ]
    """Optional. Specify how the service determines the pixel aspect ratio (PAR) for this output. The default behavior, Follow source, uses the PAR from your input video for your output. To specify a different PAR, choose any value other than Follow source. When you choose SPECIFIED for this setting, you must also specify values for the parNumerator and parDenominator settings."""
    par_denominator: NotRequired[
        "capo_mediaconvert.types.__integer_min1_max2147483647.__integerMin1Max2147483647"
    ]
    """Required when you set Pixel aspect ratio to SPECIFIED. On the console, this corresponds to any value other than Follow source. When you specify an output pixel aspect ratio (PAR) that is different from your input video PAR, provide your output PAR as a ratio. For example, for D1/DV NTSC widescreen, you would specify the ratio 40:33. In this example, the value for parDenominator is 33."""
    par_numerator: NotRequired[
        "capo_mediaconvert.types.__integer_min1_max2147483647.__integerMin1Max2147483647"
    ]
    """Required when you set Pixel aspect ratio to SPECIFIED. On the console, this corresponds to any value other than Follow source. When you specify an output pixel aspect ratio (PAR) that is different from your input video PAR, provide your output PAR as a ratio. For example, for D1/DV NTSC widescreen, you would specify the ratio 40:33. In this example, the value for parNumerator is 40."""
    per_frame_metrics: NotRequired[
        "capo_mediaconvert.types.__list_of_frame_metric_type.__listOfFrameMetricType"
    ]
    """Optionally choose one or more per frame metric reports to generate along with your output. You can use these metrics to analyze your video output according to one or more commonly used image quality metrics. You can specify per frame metrics for output groups or for individual outputs. When you do, MediaConvert writes a CSV (Comma-Separated Values) file to your S3 output destination, named after the output name and metric type. For example: videofile_PSNR.csv Jobs that generate per frame metrics will take longer to complete, depending on the resolution and complexity of your output. For example, some 4K jobs might take up to twice as long to complete. Note that when analyzing the video quality of your output, or when comparing the video quality of multiple different outputs, we generally also recommend a detailed visual review in a controlled environment. You can choose from the following per frame metrics: * PSNR: Peak Signal-to-Noise Ratio * SSIM: Structural Similarity Index Measure * MS_SSIM: Multi-Scale Similarity Index Measure * PSNR_HVS: Peak Signal-to-Noise Ratio, Human Visual System * VMAF: Video Multi-Method Assessment Fusion * QVBR: Quality-Defined Variable Bitrate. This option is only available when your output uses the QVBR rate control mode. * SHOT_CHANGE: Shot Changes"""
    scan_type_conversion_mode: NotRequired[
        "capo_mediaconvert.types.prores_scan_type_conversion_mode.ProresScanTypeConversionMode"
    ]
    """Use this setting for interlaced outputs, when your output frame rate is half of your input frame rate. In this situation, choose Optimized interlacing to create a better quality interlaced output. In this case, each progressive frame from the input corresponds to an interlaced field in the output. Keep the default value, Basic interlacing, for all other output frame rates. With basic interlacing, MediaConvert performs any frame rate conversion first and then interlaces the frames. When you choose Optimized interlacing and you set your output frame rate to a value that isn't suitable for optimized interlacing, MediaConvert automatically falls back to basic interlacing. Required settings: To use optimized interlacing, you must set Telecine to None or Soft. You can't use optimized interlacing for hard telecine outputs. You must also set Interlace mode to a value other than Progressive."""
    slow_pal: NotRequired["capo_mediaconvert.types.prores_slow_pal.ProresSlowPal"]
    """Ignore this setting unless your input frame rate is 23.976 or 24 frames per second (fps). Enable slow PAL to create a 25 fps output. When you enable slow PAL, MediaConvert relabels the video frames to 25 fps and resamples your audio to keep it synchronized with the video. Note that enabling this setting will slightly reduce the duration of your video. Required settings: You must also set Framerate to 25."""
    telecine: NotRequired["capo_mediaconvert.types.prores_telecine.ProresTelecine"]
    """When you do frame rate conversion from 23.976 frames per second (fps) to 29.97 fps, and your output scan type is interlaced, you can optionally enable hard telecine to create a smoother picture. When you keep the default value, None, MediaConvert does a standard frame rate conversion to 29.97 without doing anything with the field polarity to create a smoother picture."""


# --- restJson1 ser/de ---
def _serialize_json(value: ProresSettings) -> dict:
    out: dict = {}
    if "chroma_sampling" in value:
        import capo_mediaconvert.types.prores_chroma_sampling

        out["chromaSampling"] = (
            capo_mediaconvert.types.prores_chroma_sampling._serialize_json(
                value["chroma_sampling"]
            )
        )
    if "codec_profile" in value:
        import capo_mediaconvert.types.prores_codec_profile

        out["codecProfile"] = (
            capo_mediaconvert.types.prores_codec_profile._serialize_json(
                value["codec_profile"]
            )
        )
    if "framerate_control" in value:
        import capo_mediaconvert.types.prores_framerate_control

        out["framerateControl"] = (
            capo_mediaconvert.types.prores_framerate_control._serialize_json(
                value["framerate_control"]
            )
        )
    if "framerate_conversion_algorithm" in value:
        import capo_mediaconvert.types.prores_framerate_conversion_algorithm

        out["framerateConversionAlgorithm"] = (
            capo_mediaconvert.types.prores_framerate_conversion_algorithm._serialize_json(
                value["framerate_conversion_algorithm"]
            )
        )
    if "framerate_denominator" in value:
        out["framerateDenominator"] = value["framerate_denominator"]
    if "framerate_numerator" in value:
        out["framerateNumerator"] = value["framerate_numerator"]
    if "interlace_mode" in value:
        import capo_mediaconvert.types.prores_interlace_mode

        out["interlaceMode"] = (
            capo_mediaconvert.types.prores_interlace_mode._serialize_json(
                value["interlace_mode"]
            )
        )
    if "par_control" in value:
        import capo_mediaconvert.types.prores_par_control

        out["parControl"] = capo_mediaconvert.types.prores_par_control._serialize_json(
            value["par_control"]
        )
    if "par_denominator" in value:
        out["parDenominator"] = value["par_denominator"]
    if "par_numerator" in value:
        out["parNumerator"] = value["par_numerator"]
    if "per_frame_metrics" in value:
        import capo_mediaconvert.types.__list_of_frame_metric_type

        out["perFrameMetrics"] = (
            capo_mediaconvert.types.__list_of_frame_metric_type._serialize_json(
                value["per_frame_metrics"]
            )
        )
    if "scan_type_conversion_mode" in value:
        import capo_mediaconvert.types.prores_scan_type_conversion_mode

        out["scanTypeConversionMode"] = (
            capo_mediaconvert.types.prores_scan_type_conversion_mode._serialize_json(
                value["scan_type_conversion_mode"]
            )
        )
    if "slow_pal" in value:
        import capo_mediaconvert.types.prores_slow_pal

        out["slowPal"] = capo_mediaconvert.types.prores_slow_pal._serialize_json(
            value["slow_pal"]
        )
    if "telecine" in value:
        import capo_mediaconvert.types.prores_telecine

        out["telecine"] = capo_mediaconvert.types.prores_telecine._serialize_json(
            value["telecine"]
        )
    return out


def _deserialize_json(data: dict) -> ProresSettings:
    out: ProresSettings = {}  # type: ignore[typeddict-item]
    if data.get("chromaSampling") is not None:
        import capo_mediaconvert.types.prores_chroma_sampling

        out["chroma_sampling"] = (
            capo_mediaconvert.types.prores_chroma_sampling._deserialize_json(
                data["chromaSampling"]
            )
        )
    if data.get("codecProfile") is not None:
        import capo_mediaconvert.types.prores_codec_profile

        out["codec_profile"] = (
            capo_mediaconvert.types.prores_codec_profile._deserialize_json(
                data["codecProfile"]
            )
        )
    if data.get("framerateControl") is not None:
        import capo_mediaconvert.types.prores_framerate_control

        out["framerate_control"] = (
            capo_mediaconvert.types.prores_framerate_control._deserialize_json(
                data["framerateControl"]
            )
        )
    if data.get("framerateConversionAlgorithm") is not None:
        import capo_mediaconvert.types.prores_framerate_conversion_algorithm

        out["framerate_conversion_algorithm"] = (
            capo_mediaconvert.types.prores_framerate_conversion_algorithm._deserialize_json(
                data["framerateConversionAlgorithm"]
            )
        )
    if data.get("framerateDenominator") is not None:
        out["framerate_denominator"] = data["framerateDenominator"]
    if data.get("framerateNumerator") is not None:
        out["framerate_numerator"] = data["framerateNumerator"]
    if data.get("interlaceMode") is not None:
        import capo_mediaconvert.types.prores_interlace_mode

        out["interlace_mode"] = (
            capo_mediaconvert.types.prores_interlace_mode._deserialize_json(
                data["interlaceMode"]
            )
        )
    if data.get("parControl") is not None:
        import capo_mediaconvert.types.prores_par_control

        out["par_control"] = (
            capo_mediaconvert.types.prores_par_control._deserialize_json(
                data["parControl"]
            )
        )
    if data.get("parDenominator") is not None:
        out["par_denominator"] = data["parDenominator"]
    if data.get("parNumerator") is not None:
        out["par_numerator"] = data["parNumerator"]
    if data.get("perFrameMetrics") is not None:
        import capo_mediaconvert.types.__list_of_frame_metric_type

        out["per_frame_metrics"] = (
            capo_mediaconvert.types.__list_of_frame_metric_type._deserialize_json(
                data["perFrameMetrics"]
            )
        )
    if data.get("scanTypeConversionMode") is not None:
        import capo_mediaconvert.types.prores_scan_type_conversion_mode

        out["scan_type_conversion_mode"] = (
            capo_mediaconvert.types.prores_scan_type_conversion_mode._deserialize_json(
                data["scanTypeConversionMode"]
            )
        )
    if data.get("slowPal") is not None:
        import capo_mediaconvert.types.prores_slow_pal

        out["slow_pal"] = capo_mediaconvert.types.prores_slow_pal._deserialize_json(
            data["slowPal"]
        )
    if data.get("telecine") is not None:
        import capo_mediaconvert.types.prores_telecine

        out["telecine"] = capo_mediaconvert.types.prores_telecine._deserialize_json(
            data["telecine"]
        )
    return out
