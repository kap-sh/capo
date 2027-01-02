"""Generated from Smithy shape ``com.amazonaws.kinesis#DescribeStreamSummaryOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_kinesis.errors import DeserializationError

if TYPE_CHECKING:
    import capo_kinesis.types.stream_description_summary


class DescribeStreamSummaryOutput(TypedDict, closed=True):
    stream_description_summary: (
        "capo_kinesis.types.stream_description_summary.StreamDescriptionSummary"
    )
    """<p>A <a>StreamDescriptionSummary</a> containing information about the stream.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeStreamSummaryOutput:
    out: DescribeStreamSummaryOutput = {}  # type: ignore[typeddict-item]
    if data.get("StreamDescriptionSummary") is not None:
        import capo_kinesis.types.stream_description_summary

        out["stream_description_summary"] = (
            capo_kinesis.types.stream_description_summary._deserialize_aws_json_1_1(
                data["StreamDescriptionSummary"]
            )
        )
    else:
        raise DeserializationError(
            "DescribeStreamSummaryOutput.stream_description_summary required"
        )
    return out
