"""Generated from Smithy shape ``com.amazonaws.dynamodb#DescribeTimeToLiveOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.time_to_live_description


class DescribeTimeToLiveOutput(TypedDict, closed=True):
    time_to_live_description: NotRequired[
        "capo_dynamodb.types.time_to_live_description.TimeToLiveDescription"
    ]
    """<p></p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeTimeToLiveOutput:
    out: DescribeTimeToLiveOutput = {}  # type: ignore[typeddict-item]
    if data.get("TimeToLiveDescription") is not None:
        import capo_dynamodb.types.time_to_live_description

        out["time_to_live_description"] = (
            capo_dynamodb.types.time_to_live_description._deserialize_aws_json_1_0(
                data["TimeToLiveDescription"]
            )
        )
    return out
