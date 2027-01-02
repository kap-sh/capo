"""Generated from Smithy shape ``com.amazonaws.kinesis#DescribeStreamConsumerOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_kinesis.errors import DeserializationError

if TYPE_CHECKING:
    import capo_kinesis.types.consumer_description


class DescribeStreamConsumerOutput(TypedDict, closed=True):
    consumer_description: "capo_kinesis.types.consumer_description.ConsumerDescription"
    """<p>An object that represents the details of the consumer.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeStreamConsumerOutput:
    out: DescribeStreamConsumerOutput = {}  # type: ignore[typeddict-item]
    if data.get("ConsumerDescription") is not None:
        import capo_kinesis.types.consumer_description

        out["consumer_description"] = (
            capo_kinesis.types.consumer_description._deserialize_aws_json_1_1(
                data["ConsumerDescription"]
            )
        )
    else:
        raise DeserializationError(
            "DescribeStreamConsumerOutput.consumer_description required"
        )
    return out
