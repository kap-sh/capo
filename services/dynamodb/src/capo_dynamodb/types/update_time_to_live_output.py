"""Generated from Smithy shape ``com.amazonaws.dynamodb#UpdateTimeToLiveOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.time_to_live_specification


class UpdateTimeToLiveOutput(TypedDict, closed=True):
    time_to_live_specification: NotRequired[
        "capo_dynamodb.types.time_to_live_specification.TimeToLiveSpecification"
    ]
    """<p>Represents the output of an <code>UpdateTimeToLive</code> operation.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateTimeToLiveOutput:
    out: UpdateTimeToLiveOutput = {}  # type: ignore[typeddict-item]
    if data.get("TimeToLiveSpecification") is not None:
        import capo_dynamodb.types.time_to_live_specification

        out["time_to_live_specification"] = (
            capo_dynamodb.types.time_to_live_specification._deserialize_aws_json_1_0(
                data["TimeToLiveSpecification"]
            )
        )
    return out
