"""Generated from Smithy shape ``com.amazonaws.mediaconvert#Av1Settings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__double_min0
    import capo_mediaconvert.types.__integer_min0_max15
    import capo_mediaconvert.types.__integer_min1_max32
    import capo_mediaconvert.types.__integer_min1_max2147483647
    import capo_mediaconvert.types.__integer_min1000_max3000
    import capo_mediaconvert.types.__integer_min1000_max1152000000
    import capo_mediaconvert.types.__list_of_frame_metric_type
    import capo_mediaconvert.types.av1_adaptive_quantization
    import capo_mediaconvert.types.av1_bit_depth
    import capo_mediaconvert.types.av1_fast_decode
    import capo_mediaconvert.types.av1_film_grain_synthesis
    import capo_mediaconvert.types.av1_framerate_control
    import capo_mediaconvert.types.av1_framerate_conversion_algorithm
    import capo_mediaconvert.types.av1_gop_size_units
    import capo_mediaconvert.types.av1_qvbr_settings
    import capo_mediaconvert.types.av1_rate_control_mode
    import capo_mediaconvert.types.av1_scene_change_detect
    import capo_mediaconvert.types.av1_spatial_adaptive_quantization
    import capo_mediaconvert.types.av1_temporal_adaptive_quantization


class Av1Settings(TypedDict, closed=True):
    adaptive_quantization: NotRequired[
        "capo_mediaconvert.types.av1_adaptive_quantization.Av1AdaptiveQuantization"
    ]
    """Specify whether MediaConvert applies adaptive quantization in this output. With AV1, adaptive quantization is on or off; there is no strength to choose. Choose Auto to let MediaConvert manage adaptive quantization for you. MediaConvert enables both Spatial adaptive quantization and Temporal adaptive quantization, and you can't specify either one yourself. To choose the filters yourself, set Adaptive quantization to any of the strength values, Low, Medium, High, Higher or Max, and then use the related settings Spatial adaptive quantization and Temporal adaptive quantization. With AV1 these strength values all behave the same, because AV1 adaptive quantization has no strength. If you don't want MediaConvert to do any adaptive quantization in this transcode, set Adaptive quantization to Off. Related settings: The value that you choose here applies to the following settings: Av1SpatialAdaptiveQuantization and Av1TemporalAdaptiveQuantization."""
    bit_depth: NotRequired["capo_mediaconvert.types.av1_bit_depth.Av1BitDepth"]
    """Specify the Bit depth. You can choose 8-bit or 10-bit."""
    bitrate: NotRequired[
        "capo_mediaconvert.types.__integer_min1000_max1152000000.__integerMin1000Max1152000000"
    ]
    """Specify the average bitrate in bits per second. Required when Rate control mode is CBR."""
    fast_decode: NotRequired["capo_mediaconvert.types.av1_fast_decode.Av1FastDecode"]
    """Choose Enabled to limit the AV1 feature set that MediaConvert uses, which reduces the complexity of decoding your output in software. Keep the default value, Disabled, unless your playback devices need the simpler bitstream. Encoding with Fast decode is slightly slower and gives comparable video quality."""
    film_grain_synthesis: NotRequired[
        "capo_mediaconvert.types.av1_film_grain_synthesis.Av1FilmGrainSynthesis"
    ]
    """Film grain synthesis replaces film grain present in your content with similar quality synthesized AV1 film grain. We recommend that you choose Enabled to reduce the bandwidth of your QVBR quality level 5, 6, 7, or 8 outputs. For QVBR quality level 9 or 10 outputs we recommend that you keep the default value, Disabled. When you include Film grain synthesis, you cannot include the Noise reducer preprocessor."""
    framerate_control: NotRequired[
        "capo_mediaconvert.types.av1_framerate_control.Av1FramerateControl"
    ]
    """Use the Framerate setting to specify the frame rate for this output. If you want to keep the same frame rate as the input video, choose Follow source. If you want to do frame rate conversion, choose a frame rate from the dropdown list or choose Custom. The framerates shown in the dropdown list are decimal approximations of fractions. If you choose Custom, specify your frame rate as a fraction."""
    framerate_conversion_algorithm: NotRequired[
        "capo_mediaconvert.types.av1_framerate_conversion_algorithm.Av1FramerateConversionAlgorithm"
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
    """Specify the GOP length (keyframe interval). Use GOP size units to say whether this value is in frames or in seconds. This value must be greater than zero. With AV1, MediaConvert can't choose the GOP length for you, so you must specify it."""
    gop_size_units: NotRequired[
        "capo_mediaconvert.types.av1_gop_size_units.Av1GopSizeUnits"
    ]
    """Specify the units for GOP size. If you don't specify a value, MediaConvert treats GOP size as a number of frames. With AV1, MediaConvert can't choose the GOP length for you, so there is no automatic option here: specify the GOP length in the related setting GOP size, in frames or in seconds."""
    max_bitrate: NotRequired[
        "capo_mediaconvert.types.__integer_min1000_max1152000000.__integerMin1000Max1152000000"
    ]
    """Maximum bitrate in bits/second. For example, enter five megabits per second as 5000000. Required when Rate control mode is QVBR."""
    number_b_frames_between_reference_frames: NotRequired[
        "capo_mediaconvert.types.__integer_min0_max15.__integerMin0Max15"
    ]
    """Specify the number of B-frames between reference frames, in the range of 0-15. For AV1 encoding, we recommend the default value, 15, which gives the lowest bitrate and smallest file size. Choose a smaller number for better video quality at a higher bitrate."""
    per_frame_metrics: NotRequired[
        "capo_mediaconvert.types.__list_of_frame_metric_type.__listOfFrameMetricType"
    ]
    """Optionally choose one or more per frame metric reports to generate along with your output. You can use these metrics to analyze your video output according to one or more commonly used image quality metrics. You can specify per frame metrics for output groups or for individual outputs. When you do, MediaConvert writes a CSV (Comma-Separated Values) file to your S3 output destination, named after the output name and metric type. For example: videofile_PSNR.csv Jobs that generate per frame metrics will take longer to complete, depending on the resolution and complexity of your output. For example, some 4K jobs might take up to twice as long to complete. Note that when analyzing the video quality of your output, or when comparing the video quality of multiple different outputs, we generally also recommend a detailed visual review in a controlled environment. You can choose from the following per frame metrics: * PSNR: Peak Signal-to-Noise Ratio * SSIM: Structural Similarity Index Measure * MS_SSIM: Multi-Scale Similarity Index Measure * PSNR_HVS: Peak Signal-to-Noise Ratio, Human Visual System * VMAF: Video Multi-Method Assessment Fusion * QVBR: Quality-Defined Variable Bitrate. This option is only available when your output uses the QVBR rate control mode. * SHOT_CHANGE: Shot Changes"""
    qvbr_settings: NotRequired[
        "capo_mediaconvert.types.av1_qvbr_settings.Av1QvbrSettings"
    ]
    """Settings for quality-defined variable bitrate encoding with the AV1 codec. Use these settings only when you set QVBR for Rate control mode."""
    rate_control_mode: NotRequired[
        "capo_mediaconvert.types.av1_rate_control_mode.Av1RateControlMode"
    ]
    """'With AV1 outputs, for rate control mode, MediaConvert supports quality-defined variable bitrate (QVBR) and constant bitrate (CBR). You can''t use VBR.'"""
    scene_change_detect: NotRequired[
        "capo_mediaconvert.types.av1_scene_change_detect.Av1SceneChangeDetect"
    ]
    """Keep the default value, Enabled, to have MediaConvert insert I-frames at scene changes that it automatically detects, which improves video quality. Choose Disabled if you need a strictly fixed keyframe cadence instead. With AV1, MediaConvert doesn't support Transition detection. Transition detection is accepted for backward compatibility but behaves exactly the same as Enabled, so we recommend that you use Enabled instead. It also keeps the QVBR requirement it has for other codecs: if you choose Transition detection in an AV1 output, Rate control mode must be QVBR. Choose Enabled to get the same result with any rate control mode."""
    slices: NotRequired[
        "capo_mediaconvert.types.__integer_min1_max32.__integerMin1Max32"
    ]
    """Specify the number of slices per picture. This value must be 1, 2, 4, 8, 16, or 32. For progressive pictures, this value must be less than or equal to the number of macroblock rows. For interlaced pictures, this value must be less than or equal to half the number of macroblock rows."""
    sliding_window_ms: NotRequired[
        "capo_mediaconvert.types.__integer_min1000_max3000.__integerMin1000Max3000"
    ]
    """Optional. Specify the duration, in milliseconds, of the sliding window over which MediaConvert enforces your Peak bitrate. When you specify a Peak bitrate but omit this value, MediaConvert uses a default sliding window of 1000."""
    sliding_window_peak_bitrate: NotRequired[
        "capo_mediaconvert.types.__integer_min1000_max1152000000.__integerMin1000Max1152000000"
    ]
    """Optional. Specify an instantaneous peak bitrate ceiling, in bits/second, that MediaConvert enforces over the sliding window set by Peak bitrate window. For example, enter fifty megabits per second as 50000000. Applies in the QVBR rate control mode. When you specify a value below Max bitrate, MediaConvert raises it to Max bitrate."""
    spatial_adaptive_quantization: NotRequired[
        "capo_mediaconvert.types.av1_spatial_adaptive_quantization.Av1SpatialAdaptiveQuantization"
    ]
    """Only use this setting when you set Adaptive quantization to one of the strength values, Low, Medium, High, Higher or Max. When you set Adaptive quantization to Auto, MediaConvert enables this feature for you and you can't specify it manually. When you enable adaptive quantization, the default value for Av1SpatialAdaptiveQuantization is Enabled. Keep this default value to adjust quantization within each frame based on spatial variation of content complexity. When you enable this feature, the encoder uses fewer bits on areas that can sustain more distortion with no noticeable visual degradation and uses more bits on areas where any small distortion will be noticeable. For example, complex textured blocks are encoded with fewer bits and smooth textured blocks are encoded with more bits. Enabling this feature will almost always improve your video quality. Note, though, that this feature doesn't take into account where the viewer's attention is likely to be. If viewers are likely to be focusing their attention on a part of the screen with a lot of complex texture, you might choose to disable this feature. Related setting: With AV1 this filter is on or off; the Adaptive quantization value does not change its strength."""
    temporal_adaptive_quantization: NotRequired[
        "capo_mediaconvert.types.av1_temporal_adaptive_quantization.Av1TemporalAdaptiveQuantization"
    ]
    """Only use this setting when you set Adaptive quantization to one of the strength values, Low, Medium, High, Higher or Max. When you set Adaptive quantization to Auto, MediaConvert enables this feature for you and you can't specify it manually. When you enable adaptive quantization, the default value for Av1TemporalAdaptiveQuantization is Enabled. Keep this default value to adjust quantization within each frame based on temporal variation of content complexity. When you enable this feature, the encoder uses fewer bits on areas of the frame that aren't moving and uses more bits on complex objects with sharp edges that move a lot. For example, this feature improves the readability of text tickers on newscasts and scoreboards on sports matches. Enabling this feature will almost always improve your video quality. Note, though, that this feature doesn't take into account where the viewer's attention is likely to be. If viewers are likely to be focusing their attention on a part of the screen that doesn't have moving objects with sharp edges, such as sports athletes' faces, you might choose to set Av1TemporalAdaptiveQuantization to Disabled. Related setting: With AV1 this filter is on or off; the Adaptive quantization value does not change its strength."""


# --- restJson1 ser/de ---
def _serialize_json(value: Av1Settings) -> dict:
    out: dict = {}
    if "adaptive_quantization" in value:
        import capo_mediaconvert.types.av1_adaptive_quantization

        out["adaptiveQuantization"] = (
            capo_mediaconvert.types.av1_adaptive_quantization._serialize_json(
                value["adaptive_quantization"]
            )
        )
    if "bit_depth" in value:
        import capo_mediaconvert.types.av1_bit_depth

        out["bitDepth"] = capo_mediaconvert.types.av1_bit_depth._serialize_json(
            value["bit_depth"]
        )
    if "bitrate" in value:
        out["bitrate"] = value["bitrate"]
    if "fast_decode" in value:
        import capo_mediaconvert.types.av1_fast_decode

        out["fastDecode"] = capo_mediaconvert.types.av1_fast_decode._serialize_json(
            value["fast_decode"]
        )
    if "film_grain_synthesis" in value:
        import capo_mediaconvert.types.av1_film_grain_synthesis

        out["filmGrainSynthesis"] = (
            capo_mediaconvert.types.av1_film_grain_synthesis._serialize_json(
                value["film_grain_synthesis"]
            )
        )
    if "framerate_control" in value:
        import capo_mediaconvert.types.av1_framerate_control

        out["framerateControl"] = (
            capo_mediaconvert.types.av1_framerate_control._serialize_json(
                value["framerate_control"]
            )
        )
    if "framerate_conversion_algorithm" in value:
        import capo_mediaconvert.types.av1_framerate_conversion_algorithm

        out["framerateConversionAlgorithm"] = (
            capo_mediaconvert.types.av1_framerate_conversion_algorithm._serialize_json(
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
    if "gop_size_units" in value:
        import capo_mediaconvert.types.av1_gop_size_units

        out["gopSizeUnits"] = (
            capo_mediaconvert.types.av1_gop_size_units._serialize_json(
                value["gop_size_units"]
            )
        )
    if "max_bitrate" in value:
        out["maxBitrate"] = value["max_bitrate"]
    if "number_b_frames_between_reference_frames" in value:
        out["numberBFramesBetweenReferenceFrames"] = value[
            "number_b_frames_between_reference_frames"
        ]
    if "per_frame_metrics" in value:
        import capo_mediaconvert.types.__list_of_frame_metric_type

        out["perFrameMetrics"] = (
            capo_mediaconvert.types.__list_of_frame_metric_type._serialize_json(
                value["per_frame_metrics"]
            )
        )
    if "qvbr_settings" in value:
        import capo_mediaconvert.types.av1_qvbr_settings

        out["qvbrSettings"] = capo_mediaconvert.types.av1_qvbr_settings._serialize_json(
            value["qvbr_settings"]
        )
    if "rate_control_mode" in value:
        import capo_mediaconvert.types.av1_rate_control_mode

        out["rateControlMode"] = (
            capo_mediaconvert.types.av1_rate_control_mode._serialize_json(
                value["rate_control_mode"]
            )
        )
    if "scene_change_detect" in value:
        import capo_mediaconvert.types.av1_scene_change_detect

        out["sceneChangeDetect"] = (
            capo_mediaconvert.types.av1_scene_change_detect._serialize_json(
                value["scene_change_detect"]
            )
        )
    if "slices" in value:
        out["slices"] = value["slices"]
    if "sliding_window_ms" in value:
        out["slidingWindowMs"] = value["sliding_window_ms"]
    if "sliding_window_peak_bitrate" in value:
        out["slidingWindowPeakBitrate"] = value["sliding_window_peak_bitrate"]
    if "spatial_adaptive_quantization" in value:
        import capo_mediaconvert.types.av1_spatial_adaptive_quantization

        out["spatialAdaptiveQuantization"] = (
            capo_mediaconvert.types.av1_spatial_adaptive_quantization._serialize_json(
                value["spatial_adaptive_quantization"]
            )
        )
    if "temporal_adaptive_quantization" in value:
        import capo_mediaconvert.types.av1_temporal_adaptive_quantization

        out["temporalAdaptiveQuantization"] = (
            capo_mediaconvert.types.av1_temporal_adaptive_quantization._serialize_json(
                value["temporal_adaptive_quantization"]
            )
        )
    return out


def _deserialize_json(data: dict) -> Av1Settings:
    out: Av1Settings = {}  # type: ignore[typeddict-item]
    if data.get("adaptiveQuantization") is not None:
        import capo_mediaconvert.types.av1_adaptive_quantization

        out["adaptive_quantization"] = (
            capo_mediaconvert.types.av1_adaptive_quantization._deserialize_json(
                data["adaptiveQuantization"]
            )
        )
    if data.get("bitDepth") is not None:
        import capo_mediaconvert.types.av1_bit_depth

        out["bit_depth"] = capo_mediaconvert.types.av1_bit_depth._deserialize_json(
            data["bitDepth"]
        )
    if data.get("bitrate") is not None:
        out["bitrate"] = data["bitrate"]
    if data.get("fastDecode") is not None:
        import capo_mediaconvert.types.av1_fast_decode

        out["fast_decode"] = capo_mediaconvert.types.av1_fast_decode._deserialize_json(
            data["fastDecode"]
        )
    if data.get("filmGrainSynthesis") is not None:
        import capo_mediaconvert.types.av1_film_grain_synthesis

        out["film_grain_synthesis"] = (
            capo_mediaconvert.types.av1_film_grain_synthesis._deserialize_json(
                data["filmGrainSynthesis"]
            )
        )
    if data.get("framerateControl") is not None:
        import capo_mediaconvert.types.av1_framerate_control

        out["framerate_control"] = (
            capo_mediaconvert.types.av1_framerate_control._deserialize_json(
                data["framerateControl"]
            )
        )
    if data.get("framerateConversionAlgorithm") is not None:
        import capo_mediaconvert.types.av1_framerate_conversion_algorithm

        out["framerate_conversion_algorithm"] = (
            capo_mediaconvert.types.av1_framerate_conversion_algorithm._deserialize_json(
                data["framerateConversionAlgorithm"]
            )
        )
    if data.get("framerateDenominator") is not None:
        out["framerate_denominator"] = data["framerateDenominator"]
    if data.get("framerateNumerator") is not None:
        out["framerate_numerator"] = data["framerateNumerator"]
    if data.get("gopSize") is not None:
        out["gop_size"] = float(data["gopSize"])
    if data.get("gopSizeUnits") is not None:
        import capo_mediaconvert.types.av1_gop_size_units

        out["gop_size_units"] = (
            capo_mediaconvert.types.av1_gop_size_units._deserialize_json(
                data["gopSizeUnits"]
            )
        )
    if data.get("maxBitrate") is not None:
        out["max_bitrate"] = data["maxBitrate"]
    if data.get("numberBFramesBetweenReferenceFrames") is not None:
        out["number_b_frames_between_reference_frames"] = data[
            "numberBFramesBetweenReferenceFrames"
        ]
    if data.get("perFrameMetrics") is not None:
        import capo_mediaconvert.types.__list_of_frame_metric_type

        out["per_frame_metrics"] = (
            capo_mediaconvert.types.__list_of_frame_metric_type._deserialize_json(
                data["perFrameMetrics"]
            )
        )
    if data.get("qvbrSettings") is not None:
        import capo_mediaconvert.types.av1_qvbr_settings

        out["qvbr_settings"] = (
            capo_mediaconvert.types.av1_qvbr_settings._deserialize_json(
                data["qvbrSettings"]
            )
        )
    if data.get("rateControlMode") is not None:
        import capo_mediaconvert.types.av1_rate_control_mode

        out["rate_control_mode"] = (
            capo_mediaconvert.types.av1_rate_control_mode._deserialize_json(
                data["rateControlMode"]
            )
        )
    if data.get("sceneChangeDetect") is not None:
        import capo_mediaconvert.types.av1_scene_change_detect

        out["scene_change_detect"] = (
            capo_mediaconvert.types.av1_scene_change_detect._deserialize_json(
                data["sceneChangeDetect"]
            )
        )
    if data.get("slices") is not None:
        out["slices"] = data["slices"]
    if data.get("slidingWindowMs") is not None:
        out["sliding_window_ms"] = data["slidingWindowMs"]
    if data.get("slidingWindowPeakBitrate") is not None:
        out["sliding_window_peak_bitrate"] = data["slidingWindowPeakBitrate"]
    if data.get("spatialAdaptiveQuantization") is not None:
        import capo_mediaconvert.types.av1_spatial_adaptive_quantization

        out["spatial_adaptive_quantization"] = (
            capo_mediaconvert.types.av1_spatial_adaptive_quantization._deserialize_json(
                data["spatialAdaptiveQuantization"]
            )
        )
    if data.get("temporalAdaptiveQuantization") is not None:
        import capo_mediaconvert.types.av1_temporal_adaptive_quantization

        out["temporal_adaptive_quantization"] = (
            capo_mediaconvert.types.av1_temporal_adaptive_quantization._deserialize_json(
                data["temporalAdaptiveQuantization"]
            )
        )
    return out
