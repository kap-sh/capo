"""Generated from Smithy shape ``com.amazonaws.sfn#MapRunRedrivenEventDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sfn.types.long_arn
    import capo_sfn.types.redrive_count


class MapRunRedrivenEventDetails(TypedDict, closed=True):
    map_run_arn: NotRequired["capo_sfn.types.long_arn.LongArn"]
    """<p>The Amazon Resource Name (ARN) of a Map Run that was redriven.</p>"""
    redrive_count: NotRequired["capo_sfn.types.redrive_count.RedriveCount"]
    """<p>The number of times the Map Run has been redriven at this point in the execution's history including this event. The redrive count for a redriven Map Run is always greater than 0.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> MapRunRedrivenEventDetails:
    out: MapRunRedrivenEventDetails = {}  # type: ignore[typeddict-item]
    if data.get("mapRunArn") is not None:
        out["map_run_arn"] = data["mapRunArn"]
    if data.get("redriveCount") is not None:
        out["redrive_count"] = data["redriveCount"]
    return out
