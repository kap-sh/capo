"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#PutDestinationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.destination


class PutDestinationResponse(TypedDict, closed=True):
    destination: NotRequired["capo_cloudwatch_logs.types.destination.Destination"]
    """<p>The destination.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutDestinationResponse:
    out: PutDestinationResponse = {}  # type: ignore[typeddict-item]
    if data.get("destination") is not None:
        import capo_cloudwatch_logs.types.destination

        out["destination"] = (
            capo_cloudwatch_logs.types.destination._deserialize_aws_json_1_1(
                data["destination"]
            )
        )
    return out
