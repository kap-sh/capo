"""Generated from Smithy shape ``com.amazonaws.rekognition#StreamProcessor``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.stream_processor_name
    import capo_rekognition.types.stream_processor_status


class StreamProcessor(TypedDict, closed=True):
    name: NotRequired[
        "capo_rekognition.types.stream_processor_name.StreamProcessorName"
    ]
    """<p>Name of the Amazon Rekognition stream processor. </p>"""
    status: NotRequired[
        "capo_rekognition.types.stream_processor_status.StreamProcessorStatus"
    ]
    """<p>Current status of the Amazon Rekognition stream processor.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StreamProcessor:
    out: StreamProcessor = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        import capo_rekognition.types.stream_processor_status

        out["status"] = (
            capo_rekognition.types.stream_processor_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    return out
