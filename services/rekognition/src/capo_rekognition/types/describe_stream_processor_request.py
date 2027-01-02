"""Generated from Smithy shape ``com.amazonaws.rekognition#DescribeStreamProcessorRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.stream_processor_name


class DescribeStreamProcessorRequest(TypedDict, closed=True):
    name: "capo_rekognition.types.stream_processor_name.StreamProcessorName"
    """<p>Name of the stream processor for which you want information.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeStreamProcessorRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    return out
