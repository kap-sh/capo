"""Generated from Smithy shape ``com.amazonaws.timestreamquery#TargetDestination``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_timestream_query.types.timestream_destination


class TargetDestination(TypedDict, closed=True):
    timestream_destination: NotRequired[
        "capo_timestream_query.types.timestream_destination.TimestreamDestination"
    ]
    """<p>Query result destination details for Timestream data source.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> TargetDestination:
    out: TargetDestination = {}  # type: ignore[typeddict-item]
    if data.get("TimestreamDestination") is not None:
        import capo_timestream_query.types.timestream_destination

        out["timestream_destination"] = (
            capo_timestream_query.types.timestream_destination._deserialize_aws_json_1_0(
                data["TimestreamDestination"]
            )
        )
    return out
