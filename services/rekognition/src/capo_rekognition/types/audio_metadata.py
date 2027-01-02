"""Generated from Smithy shape ``com.amazonaws.rekognition#AudioMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.string
    import capo_rekognition.types.u_long


class AudioMetadata(TypedDict, closed=True):
    codec: NotRequired["capo_rekognition.types.string.String"]
    """<p>The audio codec used to encode or decode the audio stream. </p>"""
    duration_millis: NotRequired["capo_rekognition.types.u_long.ULong"]
    """<p>The duration of the audio stream in milliseconds.</p>"""
    sample_rate: NotRequired["capo_rekognition.types.u_long.ULong"]
    """<p>The sample rate for the audio stream.</p>"""
    number_of_channels: NotRequired["capo_rekognition.types.u_long.ULong"]
    """<p>The number of audio channels in the segment.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AudioMetadata:
    out: AudioMetadata = {}  # type: ignore[typeddict-item]
    if data.get("Codec") is not None:
        out["codec"] = data["Codec"]
    if data.get("DurationMillis") is not None:
        out["duration_millis"] = data["DurationMillis"]
    if data.get("SampleRate") is not None:
        out["sample_rate"] = data["SampleRate"]
    if data.get("NumberOfChannels") is not None:
        out["number_of_channels"] = data["NumberOfChannels"]
    return out
