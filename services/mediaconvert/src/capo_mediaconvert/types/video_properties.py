"""Generated from Smithy shape ``com.amazonaws.mediaconvert#VideoProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__integer
    import capo_mediaconvert.types.__long
    import capo_mediaconvert.types.aspect_ratio
    import capo_mediaconvert.types.codec_metadata
    import capo_mediaconvert.types.color_primaries
    import capo_mediaconvert.types.frame_rate
    import capo_mediaconvert.types.hdr_metadata
    import capo_mediaconvert.types.matrix_coefficients
    import capo_mediaconvert.types.transfer_characteristics


class VideoProperties(TypedDict, closed=True):
    bit_depth: NotRequired["capo_mediaconvert.types.__integer.__integer"]
    """The number of bits used per color component such as 8, 10, or 12 bits. Standard range (SDR) video typically uses 8-bit, while 10-bit is common for high dynamic range (HDR)."""
    bit_rate: NotRequired["capo_mediaconvert.types.__long.__long"]
    """The bit rate of the video track, in bits per second."""
    codec_metadata: NotRequired["capo_mediaconvert.types.codec_metadata.CodecMetadata"]
    """Codec-specific parameters parsed from the video essence headers. This information provides detailed technical specifications about how the video was encoded, including profile settings, resolution details, and color space information that can help you understand the source video characteristics and make informed encoding decisions. These fields are returned for H.264 (AVC), H.265 (HEVC), and MPEG-2 video, and might not be returned for other codecs. For MPEG-TS and MPEG-PS inputs, color information (color primaries, transfer characteristics, and matrix coefficients) appears in these fields rather than in the top-level videoProperties."""
    color_primaries: NotRequired[
        "capo_mediaconvert.types.color_primaries.ColorPrimaries"
    ]
    """The color space primaries of the video track, defining the red, green, and blue color coordinates used for the video. This information helps ensure accurate color reproduction during playback and transcoding."""
    display_aspect_ratio: NotRequired[
        "capo_mediaconvert.types.aspect_ratio.AspectRatio"
    ]
    """An aspect ratio expressed as a fraction with numerator and denominator values, reduced to lowest terms. Used for the sample (pixel) aspect ratio and the display aspect ratio of a video track. For example, a 720x576 anamorphic track has a sample aspect ratio of 64 / 45 and a display aspect ratio of 16 / 9. A video track can declare an aspect ratio in two independent places, and MediaConvert reports each one where it was found rather than choosing between them. The ratio declared by the container appears on the video track itself, and the ratio declared by the video essence appears under codecMetadata. When a file declares an aspect ratio in only one of the two places, the other is null; when it declares both and they disagree, you can compare them and decide which to use."""
    frame_rate: NotRequired["capo_mediaconvert.types.frame_rate.FrameRate"]
    """The frame rate of the video or audio track, expressed as a fraction with numerator and denominator values."""
    hdr_metadata: NotRequired["capo_mediaconvert.types.hdr_metadata.HdrMetadata"]
    """HDR (High Dynamic Range) metadata extracted from the container, including mastering display color volume and content light level information. This metadata is present in HDR10 and similar HDR content."""
    height: NotRequired["capo_mediaconvert.types.__integer.__integer"]
    """The height of the video track, in pixels."""
    matrix_coefficients: NotRequired[
        "capo_mediaconvert.types.matrix_coefficients.MatrixCoefficients"
    ]
    """The color space matrix coefficients of the video track, defining how RGB color values are converted to and from YUV color space. This affects color accuracy during encoding and decoding processes."""
    rotation: NotRequired["capo_mediaconvert.types.__integer.__integer"]
    """The clockwise rotation angle of the video track, in degrees, as derived from container-level metadata (e.g. the MP4 tkhd transformation matrix or the Matroska ProjectionPoseRoll element). Common values are 90, 180, and 270. This field is null when no rotation metadata is present or when the rotation is 0 degrees. For MP4, non-standard transformation matrices also yield null."""
    sample_aspect_ratio: NotRequired["capo_mediaconvert.types.aspect_ratio.AspectRatio"]
    """An aspect ratio expressed as a fraction with numerator and denominator values, reduced to lowest terms. Used for the sample (pixel) aspect ratio and the display aspect ratio of a video track. For example, a 720x576 anamorphic track has a sample aspect ratio of 64 / 45 and a display aspect ratio of 16 / 9. A video track can declare an aspect ratio in two independent places, and MediaConvert reports each one where it was found rather than choosing between them. The ratio declared by the container appears on the video track itself, and the ratio declared by the video essence appears under codecMetadata. When a file declares an aspect ratio in only one of the two places, the other is null; when it declares both and they disagree, you can compare them and decide which to use."""
    transfer_characteristics: NotRequired[
        "capo_mediaconvert.types.transfer_characteristics.TransferCharacteristics"
    ]
    """The color space transfer characteristics of the video track, defining the relationship between linear light values and the encoded signal values. This affects brightness and contrast reproduction."""
    width: NotRequired["capo_mediaconvert.types.__integer.__integer"]
    """The width of the video track, in pixels."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VideoProperties:
    out: VideoProperties = {}  # type: ignore[typeddict-item]
    if data.get("bitDepth") is not None:
        out["bit_depth"] = data["bitDepth"]
    if data.get("bitRate") is not None:
        out["bit_rate"] = data["bitRate"]
    if data.get("codecMetadata") is not None:
        import capo_mediaconvert.types.codec_metadata

        out["codec_metadata"] = (
            capo_mediaconvert.types.codec_metadata._deserialize_json(
                data["codecMetadata"]
            )
        )
    if data.get("colorPrimaries") is not None:
        import capo_mediaconvert.types.color_primaries

        out["color_primaries"] = (
            capo_mediaconvert.types.color_primaries._deserialize_json(
                data["colorPrimaries"]
            )
        )
    if data.get("displayAspectRatio") is not None:
        import capo_mediaconvert.types.aspect_ratio

        out["display_aspect_ratio"] = (
            capo_mediaconvert.types.aspect_ratio._deserialize_json(
                data["displayAspectRatio"]
            )
        )
    if data.get("frameRate") is not None:
        import capo_mediaconvert.types.frame_rate

        out["frame_rate"] = capo_mediaconvert.types.frame_rate._deserialize_json(
            data["frameRate"]
        )
    if data.get("hdrMetadata") is not None:
        import capo_mediaconvert.types.hdr_metadata

        out["hdr_metadata"] = capo_mediaconvert.types.hdr_metadata._deserialize_json(
            data["hdrMetadata"]
        )
    if data.get("height") is not None:
        out["height"] = data["height"]
    if data.get("matrixCoefficients") is not None:
        import capo_mediaconvert.types.matrix_coefficients

        out["matrix_coefficients"] = (
            capo_mediaconvert.types.matrix_coefficients._deserialize_json(
                data["matrixCoefficients"]
            )
        )
    if data.get("rotation") is not None:
        out["rotation"] = data["rotation"]
    if data.get("sampleAspectRatio") is not None:
        import capo_mediaconvert.types.aspect_ratio

        out["sample_aspect_ratio"] = (
            capo_mediaconvert.types.aspect_ratio._deserialize_json(
                data["sampleAspectRatio"]
            )
        )
    if data.get("transferCharacteristics") is not None:
        import capo_mediaconvert.types.transfer_characteristics

        out["transfer_characteristics"] = (
            capo_mediaconvert.types.transfer_characteristics._deserialize_json(
                data["transferCharacteristics"]
            )
        )
    if data.get("width") is not None:
        out["width"] = data["width"]
    return out
