"""Generated from Smithy shape ``com.amazonaws.rekognition#CreateStreamProcessorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.stream_processor_arn


class CreateStreamProcessorResponse(TypedDict, closed=True):
    stream_processor_arn: NotRequired[
        "capo_rekognition.types.stream_processor_arn.StreamProcessorArn"
    ]
    """<p>Amazon Resource Number for the newly created stream processor.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateStreamProcessorResponse:
    out: CreateStreamProcessorResponse = {}  # type: ignore[typeddict-item]
    if data.get("StreamProcessorArn") is not None:
        out["stream_processor_arn"] = data["StreamProcessorArn"]
    return out
