"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#CreateStreamOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.resource_arn


class CreateStreamOutput(TypedDict, closed=True):
    stream_arn: NotRequired["capo_kinesis_video.types.resource_arn.ResourceARN"]
    """<p>The Amazon Resource Name (ARN) of the stream.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateStreamOutput:
    out: CreateStreamOutput = {}  # type: ignore[typeddict-item]
    if data.get("StreamARN") is not None:
        out["stream_arn"] = data["StreamARN"]
    return out
